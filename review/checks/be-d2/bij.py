def faces(six):
    A,B,C,D,E,F = six
    return frozenset(frozenset([t]) if False else tuple(sorted(t)) for t in [(A,B,C),(A,E,F),(D,B,F),(D,E,C)])
def fs(six): 
    A,B,C,D,E,F = six
    return frozenset(tuple(sorted(t)) for t in [(A,B,C),(A,E,F),(D,B,F),(D,E,C)])
# DG6 sym lists (i j m; k l n) etc
DG_L = [tuple('ijmkln'), tuple('pqlnir'), tuple('rqnkjs')]
DG_R = [tuple('ijmspr'), tuple('pqlkms')]
mp_ = dict(i='a', j='d', k='c', l='b', m='p', p='r', q='f', r='e', s='q', n='x')
BE_L = [tuple('abxcdp'), tuple('cdxefq'), tuple('efxbar')]
BE_R = [tuple('qpraed'), tuple('qprbfc')]
f = lambda ls: sorted(map(lambda s: sorted(fs(s)), ls))
print('DG->BE LHS', sorted(map(lambda s: sorted(fs(tuple(mp_[c] for c in s))), DG_L)) == f(BE_L))
print('DG->BE RHS', sorted(map(lambda s: sorted(fs(tuple(mp_[c] for c in s))), DG_R)) == f(BE_R))
# TW (5): j12->a, j13->d, j14->e, j23->p, j24->r, j25->b, j34->q, j35->c, j45->f, j15->x
tw = {'12':'a','13':'d','14':'e','23':'p','24':'r','25':'b','34':'q','35':'c','45':'f','15':'x'}
T = lambda *s: tuple(tw[x] for x in s)
TW_L = [T('13','34','14','45','15','35'), T('12','24','14','45','15','25'), T('12','23','13','35','15','25')]
TW_R = [T('23','34','24','14','12','13'), T('23','34','24','45','25','35')]
print('TW->BE LHS', sorted(map(lambda s: sorted(fs(s)), TW_L)) == f(BE_L), 'RHS', sorted(map(lambda s: sorted(fs(s)), TW_R)) == f(BE_R))
# TV: points d,a,b,c,e = 1..5 ; ab=j23 ...
tv = {'ab':'23','ac':'24','bc':'34','ad':'12','bd':'13','cd':'14','ae':'25','be':'35','ce':'45','r':'15'}
inv = {v:k for k,v in tv.items()}
TVR = [('ab','ad','bd','r','be','ae'), ('bc','bd','cd','r','ce','be'), ('ac','ad','cd','r','ce','ae')]
TVL = [('ab','ac','bc','cd','bd','ad'), ('ab','ac','bc','ce','be','ae')]
tw_r_in_tv = lambda ls: sorted(sorted(fs(tuple(inv[tw_k] for tw_k in [None]))) for _ in []) 
TWtv = lambda ls: sorted(sorted(fs(tuple(inv[x] for x in s))) for s in ls)
TWraw_L = [('13','34','14','45','15','35'), ('12','24','14','45','15','25'), ('12','23','13','35','15','25')]
TWraw_R = [('23','34','24','14','12','13'), ('23','34','24','45','25','35')]
print('TW->TV: BE-RHS (3 terms)', TWtv(TWraw_L) == sorted(sorted(fs(s)) for s in TVR), ' LHS(2)', TWtv(TWraw_R) == sorted(sorted(fs(s)) for s in TVL))
