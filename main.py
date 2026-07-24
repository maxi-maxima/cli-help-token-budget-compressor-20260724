import argparse,re,json,sys
RISK=re.compile(r'\b(delete|remove|drop|force|token|secret|password|credential|exec|eval|overwrite)\b',re.I)
def compress(text):
    lines=[l.rstrip() for l in text.splitlines() if l.strip()]
    usage=next((l for l in lines if l.lower().startswith('usage')), '')
    opts=[]
    for l in lines:
        m=re.match(r'\s*(-{1,2}[\w-]+(?:[, ]+--?[\w-]+)?)(?:[ =][A-Z_<>]+)?\s+(.*)',l)
        if m: opts.append({'flag':m.group(1).strip(),'hint':m.group(2).strip()[:90],'risk':bool(RISK.search(l))})
    return {'usage':usage,'options':opts[:40],'estimated_tokens':max(1,len(text)//4),'compact_tokens':max(1,(len(usage)+sum(len(o['flag'])+len(o['hint']) for o in opts[:40]))//4),'risk_flags':[o['flag'] for o in opts if o['risk']]}
def main(argv=None):
    p=argparse.ArgumentParser(description='Compress CLI help into an agent-friendly JSON card')
    p.add_argument('help_file')
    a=p.parse_args(argv)
    print(json.dumps(compress(open(a.help_file,encoding='utf-8').read()),indent=2))
if __name__=='__main__': main()
