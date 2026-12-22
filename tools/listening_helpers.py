import base64,io
from PIL import Image
def blank(q,w=None):
    st=' style="min-width:%dpx"'%w if w else ''
    return '<span class="q-box">%d</span><input class="blank" data-q="%d" type="text" autocomplete="off" spellcheck="false"%s>'%(q,q,st)
def line(t): return '<div class="note-line">%s</div>'%t
def sub(t): return '<div class="subheading">%s</div>'%t
def mcq(q,text,opts):
    h='<div class="mcq-block" data-q="%d"><div class="mcq-q"><span class="q-box">%d</span> %s</div>'%(q,q,text)
    for L,t in opts: h+='<label class="mcq-option" onclick="selectMCQ(this,%d,\'%s\')"><span class="letter">%s</span><span class="text">%s</span></label>'%(q,L,L,t)
    return h+'</div>'
def multi(g,q1,q2,text,opts):
    h='<div class="multi-block" data-group="%s" data-cap="%d"><div class="mcq-q">%s<div class="mq-t">%s</div></div>'%(g,q2-q1+1,''.join('<span class="q-box">%d</span>'%q for q in range(q1,q2+1)),text)
    for L,t in opts: h+='<label class="multi-option" onclick="toggleMulti(this,\'%s\',\'%s\')"><span class="check">✓</span><span class="text">%s. %s</span></label>'%(g,L,L,t)
    return h+'</div>'
def title(t,extra=''): return '<div class="section-title"%s>%s</div>'%(extra,t)
INS=lambda t:'<div class="instructions markable">%s</div>'%t
BADGE='<div class="section-meta"><span class="practice-badge">Practice this section only</span></div>'
def matchblock(ident,rows,opts,hint='Tap an option first, then tap a blank above — or drag an option into a blank'):
    h='<div class="match-block" data-block="%s"><div class="match-area">'%ident
    for q,l in rows:
        h+='<div class="match-row markable"><span class="match-label"><span class="q-box">%d</span> %s</span><div class="drop-zone" data-q="%d" onclick="selectDrop(%d)">Drop answer here</div></div>'%(q,l,q,q)
    h+='</div><div class="options-pool"><div class="hint">%s</div>'%hint
    for L_,tx in opts:
        h+='<div class="opt-chip" data-val="%s" draggable="true" onclick="pickChip(this,\'%s\')">%s. %s</div>'%(L_,L_,L_,tx)
    return h+'</div></div>'
def letterrow(q,label,letters):
    btns=''.join('<button type="button" class="letter-btn no-hl" data-val="%s" onclick="selectLetter(%d,\'%s\',this)">%s</button>'%(L_,q,L_,L_) for L_ in letters)
    return '<div class="map-q-row markable"><span class="label"><span class="q-box">%d</span> %s</span><div class="letter-opts no-hl" data-q="%d">%s</div></div>'%(q,label,q,btns)
def imgurl(path):
    b=io.BytesIO(); Image.open(path).convert('RGB').save(b,'JPEG',quality=88,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
