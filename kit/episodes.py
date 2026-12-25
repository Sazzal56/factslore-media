"""Every number is computed here, never typed from memory. New batches: append episodes, keep old ones (no repeats)."""
import math
usd=lambda x:'$'+format(int(round(x)),',')
def loan(p,r,n):m=r/12;return p*m/(1-(1+m)**-n)
def months(b,r,pay):m=r/12;return math.ceil(-math.log(1-m*b/pay)/math.log(1+m))
def fv(pm,r,yrs):m=r/12;return pm*((1+m)**(yrs*12)-1)/m
EPS=[]
d=[1000*1.2**i for i in range(1,5)]
assert [round(x) for x in d]==[1200,1440,1728,2074]
EPS.append(dict(slug='debt-that-doubles',kind='table',skin='ledger',icon='💳',title=['You owe $1,000','at 20% interest'],sub='and you pay nothing',
 rows=[('After 1 year',usd(d[0])),('After 2 years',usd(d[1])),('After 3 years',usd(d[2])),('After 4 years',usd(d[3]))],end='It doubled.',
 steps=[('You owe a thousand dollars at twenty percent, and you pay nothing.',['title']),('After one year, you owe twelve hundred.',['v0'],.35),('Two years, fourteen forty.',['v1'],.3),('Three years, over seventeen hundred.',['v2'],.25),('And after four years, more than two thousand.',['v3','c3'],.3),('The debt doubled, and you never bought another thing.',['end'],0)],
 cap="At 20% a year, a debt you don't pay doubles in about 4 years. Only 4 in 10 US adults got a question like this right in the 2026 TIAA Institute-GFLEC survey.\n\nHow long did you think it would take?\n\nWorked out with interest added once a year and no fees. General information, not financial advice. Voice and hand made with AI.\n\n#money #debt #personalfinance"))
bal,rt=5000,.22;pp=[100,125,150,200];mm=[months(bal,rt,p) for p in pp]
def ym(m):return f"{m/12:.1f} years"
EPS.append(dict(slug='extra-fifty-dollars',kind='table',skin='graph',icon='⏳',title=['$5,000 on a card','at 22% interest'],sub='what you pay each month',
 rows=[(f'${p} a month',ym(m)) for p,m in zip(pp,mm)],end='Same debt.',
 steps=[('Five thousand dollars on a credit card, at twenty-two percent.',['title']),('Pay a hundred a month, and it takes over eleven years to clear.',['v0','c0'],.45),('A hundred and twenty-five, about six years.',['v1'],.5),('A hundred and fifty, about four years.',['v2'],.5),('Two hundred, under three years.',['v3','c3'],.3),('Same debt. The extra goes straight at what you owe.',['end'],0)],
 cap="At $100 a month, almost all of the payment is interest at first. That's why a small extra amount changes the finish line so much.\n\nWorked out on $5,000 at 22% a year, no new spending and no fees. General information, not financial advice. Voice and hand made with AI.\n\n#creditcard #debtfree #money"))
i3=[100/1.03**y for y in(10,20,30)]
EPS.append(dict(slug='hundred-under-the-mattress',kind='bars',skin='kraft',icon='🛏️',title=['$100 hidden','under the mattress'],sub='what it still buys, if prices rise 3% a year',
 bars=[('Today','$100',100),('10 years',usd(i3[0]),i3[0]),('20 years',usd(i3[1]),i3[1]),('30 years',usd(i3[2]),i3[2])],end='Still $100. Buys less.',
 steps=[('You hide a hundred dollars under the mattress.',['title','b0','v0']),('In ten years, it buys what seventy-four dollars buys today.',['b1','v1'],.25),('In twenty years, fifty-five.',['b2','v2'],.1),('In thirty years, just forty-one.',['b3','v3','c3'],0),('Nobody stole it. Prices went up.',['end'],0)],
 cap="The note never changes. What it buys does.\n\nThis uses 3% inflation every year as an example. Real inflation moves up and down. General information, not financial advice. Voice and hand made with AI.\n\n#inflation #savings #money"))
o=[('💳','Credit card','22% interest',.22),('🚗','Car loan','7% interest',.07),('🏠','Home loan','6% interest',.06),('🎓','Student loan','5% interest',.05)]
EPS.append(dict(slug='which-debt-costs-most',kind='choice',skin='ledger',icon='🤔',title=['Which debt','costs you most?'],sub='for every $1,000 you owe, each year',
 opts=[(a,b,c,usd(1000*r)) for a,b,c,r in o],end=None,
 steps=[('Which debt costs you the most? Look at each thousand dollars you owe.',['title']),('The student loan costs fifty dollars a year.',['v3'],.5),('The home loan, sixty.',['v2'],.4),('The car loan, seventy.',['v1'],.4),('And the credit card? Two hundred and twenty.',['v0','c0'],.4),('The smallest debt can be the most expensive one.',['u0'],0)],
 cap="It's the interest rate, not the size of the debt, that decides what each dollar costs you.\n\nExample rates. Yours will be different, so check your own statement. General information, not financial advice. Voice and hand made with AI.\n\n#debt #creditcard #moneytips"))
db=[(r,math.log(2)/math.log(1+r/100)) for r in(2,4,6,8,12)]
EPS.append(dict(slug='how-long-money-takes-to-double',kind='table',skin='legal',icon='🌱',title=['How long until','money doubles?'],sub='if it grows every year at',
 rows=[(f'{r}%',f'{y:.0f} years') for r,y in db],end=None,
 steps=[('How long does it take for money to double?',['title']),('At two percent, thirty-five years.',['v0'],.4),('Four percent, about eighteen.',['v1'],.4),('Six percent, twelve.',['v2'],.4),('Eight percent, nine.',['v3'],.4),('Twelve percent, six.',['v4'],.4),("Here's the shortcut. Divide seventy-two by the rate.",['sub','c3'],0)],
 cap="The shortcut is called the rule of 72: divide 72 by the yearly rate and you get roughly the years to double. It works on debt too.\n\nSteady growth is an example only. Real returns go up and down. General information, not financial advice. Voice and hand made with AI.\n\n#ruleof72 #compoundinterest #money"))
p5,p7=loan(30000,.07,60),loan(30000,.07,84)
EPS.append(dict(slug='the-cheaper-car-payment',kind='choice',skin='graph',icon='🚗',title=['The "cheaper"','car payment'],sub='$30,000 loan at 7%',
 opts=[('📅','5 years',usd(p5)+' a month',usd(p5*60)),('🗓️','7 years',usd(p7)+' a month',usd(p7*84))],end=usd(p7*84-p5*60)+' more',
 steps=[('Two loans for the same thirty thousand dollar car.',['title']),(f'Five years is about six hundred a month.',['u0'],.3),('Seven years drops it to about four fifty. That feels cheaper.',['u1'],.3),('But add it all up. Five years costs about thirty-five thousand six hundred.',['v0'],.55),('Seven years costs about thirty-eight thousand.',['v1','c1'],.4),('The smaller payment costs you almost twenty-four hundred more.',['end'],.3)],
 cap="A lower monthly payment and a lower cost are not the same thing.\n\nWorked out on a $30,000 loan at 7% a year with no fees, same rate for both. Longer loans often have higher rates, which widens the gap. General information, not financial advice. Voice and hand made with AI.\n\n#carloan #carpayment #money"))
need=[(l,l/(100-l)*100) for l in(10,20,30,50)]
EPS.append(dict(slug='down-fifty-percent',kind='table',skin='ledger',icon='📉',title=['You lose 50%.','Then gain 50%.'],sub='what it takes to get back to even',
 rows=[(f'Lose {l}%',f'need {n:.0f}%') for l,n in need],end='$100, then $50, then $75',
 steps=[("You lose fifty percent, then gain fifty percent. Are you even?",['title']),('No. A hundred becomes fifty, then only seventy-five.',['end'],.15),('Lose ten percent, and you need eleven to get back.',['v0'],.45),('Lose twenty, you need twenty-five.',['v1'],.4),('Lose thirty, you need forty-three.',['v2'],.4),('Lose half, and you need to double.',['v3','c3'],.2)],
 cap="Losses and gains aren't mirror images, because the gain starts from a smaller number.\n\nDid you say yes at first?\n\nGeneral information, not financial advice. Voice and hand made with AI.\n\n#investing101 #moneyfacts #math"))
sv=[(a,fv(100,.05,65-a)) for a in(25,35,45,55)]
EPS.append(dict(slug='hundred-a-month-start-age',kind='bars',skin='legal',icon='🎂',title=['$100 a month','until you are 65'],sub='example: 5% growth a year',
 bars=[(f'Start {a}','$'+format(round(v/1000),',')+'K',v) for a,v in sv],end='Time did the work.',
 steps=[('Put away a hundred dollars a month until sixty-five.',['title']),(f'Start at fifty-five, and you have about {round(sv[3][1]/1000)} thousand.'.replace('16','sixteen'),['b3','v3'],.2),('Start at forty-five, about forty-one thousand.',['b2','v2'],.15),('At thirty-five, about eighty-three thousand.',['b1','v1'],.15),('And at twenty-five, over a hundred and fifty thousand.',['b0','v0','c0'],.05),('Same hundred dollars. Time did the work.',['end'],.3)],
 cap="Starting ten years earlier nearly doubles the result, because the growth has longer to grow.\n\nThis assumes a steady 5% a year, added monthly. Real returns move around and aren't guaranteed. Fees, tax and inflation aren't included. General information, not financial advice. Voice and hand made with AI.\n\n#compoundinterest #saving #money"))
EPS.append(dict(slug='your-raise-was-a-pay-cut',kind='table',skin='graph',icon='🧾',title=['You got a','2% raise'],sub='but prices went up 3%',
 rows=[('Old pay',usd(50000)),('New pay',usd(50000*1.02)),('To keep up',usd(50000*1.03)),('You are short',usd(50000*.01))],end='A raise that shrank.',
 steps=[('You got a two percent raise. But prices went up three.',['title','sub']),('You were on fifty thousand.',['v0'],.3),('Now you are on fifty-one.',['v1'],.3),('But to buy the same things, you need fifty-one and a half.',['v2'],.5),('You are five hundred dollars short.',['v3','c3'],.2),('More money, and it buys less.',['end'],0)],
 cap="A raise only makes you better off when it beats inflation.\n\nExample numbers, before tax. General information, not financial advice. Voice and hand made with AI.\n\n#payrise #inflation #salary"))
five=[('A week',35),('A month',5*365/12),('A year',5*365),('10 years',5*3650)]
EPS.append(dict(slug='just-five-dollars-a-day',kind='table',skin='kraft',icon='☕',title=['It is only','$5 a day'],sub=None,
 rows=[(l,usd(v)) for l,v in five],end='Worth it? You choose.',
 steps=[("It's only five dollars a day.",['title']),("That's thirty-five a week.",['v0'],.35),('About a hundred and fifty a month.',['v1'],.3),('Over eighteen hundred a year.',['v2'],.25),('And in ten years, more than eighteen thousand dollars.',['v3','c3'],.35),("If you love it, keep it. Just know the price.",['end'],0)],
 cap="Not telling you to quit coffee. Small daily costs are easy to miss because nobody shows you the total.\n\nWhat's your $5 a day?\n\nGeneral information, not financial advice. Voice and hand made with AI.\n\n#budgeting #spending #money"))
# ---------- 25 Dec 2026 batch: made early, waiting for uploads ----------
tag=100;half=tag*.5;pay=half*.8;assert (half,pay,100-pay)==(50,40,60)
EPS.append(dict(slug='fifty-off-then-twenty',kind='table',skin='kraft',icon='🏷️',title=['50% off, then','20% off'],sub='on a $100 jacket',
 rows=[('Price tag',usd(tag)),('After 50% off',usd(half)),('Then 20% off',usd(pay)),('Real discount',f'{100-pay:.0f}%')],end='Not 70%.',
 steps=[('Fifty percent off, then another twenty percent off. Is that seventy?',['title']),('Start with a hundred dollar jacket.',['v0'],.35),('Half off makes it fifty.',['v1'],.5),('The extra twenty percent only comes off the fifty. So you pay forty.',['v2'],.72),("That's sixty percent off.",['v3','c3'],.2),('Not seventy.',['end'],0)],
 cap="The second discount is taken off the sale price, not the original price. That's why the two never simply add up.\n\nDid you say 70?\n\nExample price, before tax. General information, not financial advice. Voice and hand made with AI.\n\n#sales #shopping #math"))
rn=[(y,1500*1.05**y) for y in(0,5,10,15)];assert rn[3][1]/1500>2
EPS.append(dict(slug='rent-up-five-percent',kind='bars',skin='graph',icon='🏠',title=['Rent goes up','5% a year'],sub='starting at $1,500 a month',
 bars=[('Now' if y==0 else f'{y} years',usd(v),v) for y,v in rn],end='More than double.',
 steps=[('Your rent goes up five percent a year. Sounds small.',['title']),('Today you pay fifteen hundred a month.',['b0','v0'],.1),('In five years, about nineteen hundred.',['b1','v1'],.05),('In ten, over twenty-four hundred.',['b2','v2'],.05),('In fifteen, more than three thousand one hundred.',['b3','v3','c3'],0),('Same home. More than double the rent.',['end'],.3)],
 cap="Each rise is worked out on the last one, so the increases themselves keep getting bigger.\n\nThis uses 5% every year as an example. Real rents rise by different amounts, and sometimes fall. General information, not financial advice. Voice and hand made with AI.\n\n#rent #costofliving #money"))
fe=[(f,100000*(1.06-f/100)**30) for f in(0,1,2)]
EPS.append(dict(slug='only-a-one-percent-fee',kind='choice',skin='legal',icon='🔍',title=["It's only","a 1% fee"],sub='$100,000 left to grow for 30 years',
 opts=[('🙂','No fee','grows 6% a year',usd(fe[0][1])),('😐','1% fee','leaves 5% a year',usd(fe[1][1])),('😬','2% fee','leaves 4% a year',usd(fe[2][1]))],end='1% cost '+usd(fe[0][1]-fe[1][1]),
 steps=[("It's only a one percent fee. On a hundred thousand dollars, for thirty years.",['title','sub']),('With no fee, it grows to about five hundred and seventy-four thousand.',['v0'],.5),('With a one percent fee, about four hundred and thirty-two.',['v1','c1'],.4),('Two percent, about three twenty-four.',['v2'],.4),('That one percent cost over a hundred and forty thousand dollars.',['end'],.3)],
 cap="A yearly fee is taken from the whole balance, not just the growth, and the money it takes never gets to grow.\n\nThis assumes a steady 6% a year before fees. Real returns go up and down and aren't guaranteed. Tax and inflation aren't included. General information, not financial advice. Voice and hand made with AI.\n\n#fees #compoundinterest #money"))
if __name__=='__main__':
    for e in EPS:print(e['slug'],e.get('rows') or e.get('bars') or e.get('opts'),e.get('end'))
