#!/usr/bin/env python3
"""Pure-Python Ed25519 (RFC 8032 reference math). No external deps.
Slow but correct; used for low-frequency approval/execution signatures.
Private keys must live OUTSIDE the project (see sign_tools.py)."""
import hashlib
_b=256; _q=2**255-19; _l=2**252+27742317777372353535851937790883648493
def _H(m): return hashlib.sha512(m).digest()
def _expmod(b,e,m):
    r=1
    while e>0:
        if e&1: r=(r*b)%m
        b=(b*b)%m; e>>=1
    return r
_d=-121665*_expmod(121666,_q-2,_q)%_q
_I=_expmod(2,(_q-1)//4,_q)
def _xrecover(y):
    xx=(y*y-1)*_expmod(_d*y*y+1,_q-2,_q)%_q
    x=_expmod(xx,(_q+3)//8,_q)
    if (x*x-xx)%_q!=0: x=(x*_I)%_q
    if x%2!=0: x=_q-x
    return x
_By=4*_expmod(5,_q-2,_q)%_q; _Bx=_xrecover(_By); _B=[_Bx%_q,_By%_q]
def _edwards(P,Q):
    x1,y1=P; x2,y2=Q; t=_d*x1*x2*y1*y2%_q
    return [(x1*y2+x2*y1)*_expmod(1+t,_q-2,_q)%_q,(y1*y2+x1*x2)*_expmod(1-t,_q-2,_q)%_q]
def _scalarmult(P,e):
    if e==0: return [0,1]
    Q=_scalarmult(P,e//2); Q=_edwards(Q,Q)
    return _edwards(Q,P) if e&1 else Q
def _encodeint(y): return y.to_bytes(32,'little')
def _encodepoint(P):
    bits=[(P[1]>>i)&1 for i in range(255)]+[(P[0]&1)]
    return bytes(sum(bits[i*8+j]<<j for j in range(8)) for i in range(32))
def _bit(h,i): return (h[i//8]>>(i%8))&1
def _publickey(sk):
    h=_H(sk); a=2**254+sum(2**i*_bit(h,i) for i in range(3,254))
    return _encodepoint(_scalarmult(_B,a))
def _Hint(m): h=_H(m); return sum(2**i*_bit(h,i) for i in range(512))
def _signature(m,sk,pk):
    h=_H(sk); a=2**254+sum(2**i*_bit(h,i) for i in range(3,254))
    r=_Hint(h[32:]+m); R=_scalarmult(_B,r)
    S=(r+_Hint(_encodepoint(R)+pk+m)*a)%_l
    return _encodepoint(R)+_encodeint(S)
def _isoncurve(P):
    x,y=P; return (-x*x+y*y-1-_d*x*x*y*y)%_q==0
def _decodeint(s): return int.from_bytes(s,'little')
def _decodepoint(s):
    y=sum(2**i*_bit(s,i) for i in range(255)); x=_xrecover(y)
    if x&1!=_bit(s,255): x=_q-x
    P=[x,y]
    if not _isoncurve(P): raise ValueError("point not on curve")
    return P
def keypair(seed32):
    assert len(seed32)==32
    return seed32,_publickey(seed32)
def sign(msg,seed32):
    return _signature(msg,seed32,_publickey(seed32))
def verify(sig,msg,pk):
    try:
        if len(sig)!=64 or len(pk)!=32: return False
        R=_decodepoint(sig[:32]); A=_decodepoint(pk); S=_decodeint(sig[32:])
        if S>=_l: return False
        h=_Hint(sig[:32]+pk+msg)
        return _scalarmult(_B,S)==_edwards(R,_scalarmult(A,h))
    except Exception:
        return False
if __name__=="__main__":
    # RFC8032 test vector 1
    sk=bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    pk=bytes.fromhex("d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a")
    assert _publickey(sk)==pk
    sig=sign(b"",sk)
    assert sig.hex()=="e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b"
    assert verify(sig,b"",pk) and not verify(sig,b"x",pk)
    print("ed25519 RFC8032 vector OK")
