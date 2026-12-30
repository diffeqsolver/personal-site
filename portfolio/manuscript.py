"""Build the web edition from the author's amsart source. Requires pandoc."""
import re,subprocess
from pathlib import Path

def convert():
    raw=(Path(__file__).parent/'manuscript/main.tex').read_text()
    s=raw.split(r'\begin{abstract}')[1].split(r'\end{thebibliography}')[0]
    s=r'\section*{Abstract}'+s.replace(r'\end{abstract}','').replace(r'\maketitle','')
    s=s.replace(r'\begin{thebibliography}{9}',r'\section*{References}')
    s=re.sub(r'\\(?:begin|end){center}|\\vspace{2pt}|\\label{sec:second-form}','',s)
    tokens={}
    def tag(html,block=False):
        key=f'MANUSCRIPTTOKEN{len(tokens)}X'
        tokens[key]=html
        return '\n\n'+key+'\n\n' if block else key
    labels={}
    sections=re.split(r'\\section{',s)
    for n,sec in enumerate(sections):
        for j,key in enumerate(re.findall(r'\\label{(eq:[^}]+)}',sec),1):
            labels[key]=f'{n}.{j}'
        counts={}
        def statement(m):
            kind,title=m.groups()
            key='definition' if kind=='example' else kind
            counts[key]=counts.get(key,0)+1
            number='' if kind in ('remark','proof') else f' {n}.{counts[key]}'
            suffix=f' ({title})' if title else ''
            return tag(f'<div class="statement {kind}">',True)+r'\textbf{'+kind.title()+number+suffix+'.} '
        sec=re.sub(r'\\begin{(theorem|proof|remark|example|definition)}(?:\[([^]]+)\])?',statement,sec)
        sections[n]=re.sub(r'\\end{(theorem|proof|remark|example|definition)}',lambda m:tag('</div>',True),sec)
    s=r'\section{'.join(sections)
    for j,key in enumerate(re.findall(r'\\label{(fig:[^}]+)}',s),1):labels[key]=str(j)
    def figure(m):
        name,caption,key=m.groups()
        return tag(f'<figure id="{key}"><img data-asset="{name}" alt="Figure {labels[key]} – {name.replace("_"," ")}"><figcaption>',True)+r'\textbf{Figure '+labels[key]+'.} '+caption+tag('</figcaption></figure>',True)
    s=re.sub(r'\\begin{figure}.*?{figures/(.*?)\.pdf}.*?\\caption{(.*?)}\s*\\label{(.*?)}\s*\\end{figure}',figure,s,flags=re.S)
    def numbered(expr,key):
        return tag(f'<div class="equation" id="{key}">',True)+r'\['+expr.strip()+r'\]'+tag(f'<span>({labels[key]})</span></div>',True)
    s=re.sub(r'\\begin{equation}\\label{(.*?)}(.*?)\\end{equation}',lambda m:numbered(m[2],m[1]),s,flags=re.S)
    def align(m):
        return ''.join(numbered(expr.replace('&',''),key) for expr,key in re.findall(r'(.*?)\\label{(.*?)}',m[1].replace('\\\\',''),re.S))
    s=re.sub(r'\\begin{align}(.*?)\\end{align}',align,s,flags=re.S)
    def ref(m):
        key=m[2]; value=labels[key]
        if m[1]=='eqref':value=f'({value})'
        return tag(f'<a href="#{key}">{value}</a>')
    s=re.sub(r'\\(eqref|ref){(.*?)}',ref,s)
    for num,key in enumerate(['docarmo','katz'],1):
        s=s.replace(r'\bibitem{'+key+'}',tag(f'<span id="{key}">[{num}]</span> ',True))
        def cite(m):
            page=', '+m[1].replace('~',' ').replace('--','–') if m[1] else ''
            return tag(f'<a href="#{key}">[{num}{page}]</a>')
        s=re.sub(r'\\cite(?:\[([^]]+)\])?{'+key+'}',cite,s)
    out=subprocess.check_output(['pandoc','-f','latex','-t','html5','--mathml','--number-sections','--shift-heading-level-by=1','--wrap=none'],text=True,input=s)
    for key,val in tokens.items():
        assert key in out,key
        out=out.replace('<p>'+key+'</p>',val).replace(key,val)
    return out.replace('data-number="0.', 'data-number="').replace('class="header-section-number">0.', 'class="header-section-number">')
if __name__=='__main__': print(convert())
