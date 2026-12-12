# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import textwrap
def stamp(ms,sep):
    s,m=divmod(ms,1000);h,s=divmod(s,3600);mi,s=divmod(s,60)
    return f"{h:02}:{mi:02}:{s:02}{sep}{m:03}"
def run(d):
    width=num(d["line_width"],20,80);last=0;srt=[];vtt=[]
    for i,x in enumerate(rows(d["cues"],500),1):
        a=num(x["start_ms"],0,86400000);b=num(x["end_ms"],a+1,86400000)
        if a<last:raise ValueError("overlap")
        t=" ".join(text(x["text"],500).split())
        if "-->" in t or any(ord(c)<32 for c in t):raise ValueError("invalid cue text")
        t="\n".join(textwrap.wrap(t,width=width,break_long_words=True,break_on_hyphens=False))
        import html
        srt.append(f"{i}\n{stamp(a,',')} --> {stamp(b,',')}\n{html.escape(t,quote=False)}")
        vtt.append(f"{stamp(a,'.')} --> {stamp(b,'.')}\n{html.escape(t,quote=False)}")
        last=b
    return {"cue_count":len(srt),"srt":"\n\n".join(srt)+"\n","vtt":"WEBVTT\n\n"+"\n\n".join(vtt)+"\n"}
