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
# ---------- 27 Dec 2026 batch: follow-up to the 50% loss reel, plus three new topics ----------
gy=[100*1.1**i for i in range(4)];gy.append(gy[3]*.75);assert [round(x,2) for x in gy]==[100,110,121,133.1,99.83]
EPS.append(dict(slug='three-good-years-one-bad',kind='bars',skin='ledger',icon='📈',title=['Up 10%, 3 times.','Then down 25%.'],sub='are you ahead? starting with $100',
 bars=[(l,usd(v) if i<4 else f'${v:.2f}',v) for i,(l,v) in enumerate(zip(('Start','Year 1','Year 2','Year 3','Year 4'),gy))],end='Three good years, gone.',
 steps=[('Up ten percent, three years in a row. Then down twenty-five. Are you ahead?',['title']),('Start with a hundred dollars.',['b0','v0'],.1),('One good year, a hundred and ten.',['b1','v1'],.1),('Two, one twenty-one.',['b2','v2'],0),('Three, one thirty-three.',['b3','v3'],0),('Then one bad year. Ninety-nine dollars and eighty-three cents.',['b4','v4','c4'],.15),('Three good years, wiped out by one bad one.',['end'],0)],
 cap="The 25% comes off a bigger number than the one you started with, so it takes back all three gains.\n\nDid you think you'd be ahead?\n\nExample numbers only. Real returns are uneven and aren't guaranteed. General information, not financial advice. Voice and hand made with AI.\n\n#moneyfacts #math #investing101"))
cheap,good=50*5,150;assert cheap-good==100
EPS.append(dict(slug='the-cheap-boots',kind='choice',skin='kraft',icon='🥾',title=['The cheap boots','cost more'],sub='what you pay over 5 years',
 optmax=300,opts=[('🥾','$50 pair','lasts 1 year',usd(cheap)),('🥾','$150 pair','lasts 5 years',usd(good))],end=usd(cheap-good)+' more',
 steps=[('Two pairs of boots. One is fifty dollars, one is a hundred and fifty.',['title']),('The fifty dollar pair lasts a year, so in five years you buy it five times.',['u0'],.3),("That's two hundred and fifty dollars.",['v0','c0'],.3),('The other pair lasts all five years. You pay a hundred and fifty, once.',['u1','v1'],.2),('The cheaper boots cost a hundred dollars more.',['end'],.4)],
 cap="Price divided by how long it lasts tells you more than the price tag does.\n\nIt doesn't always go this way. Sometimes the cheap pair lasts just as long, and then it really is cheaper.\n\nWhat did you buy once that's still going?\n\nExample prices. General information, not financial advice. Voice and hand made with AI.\n\n#costperwear #budgeting #money"))
# IRS, tax year 2026, single: 12% up to $50,400 of taxable income, 22% above it (irs.gov, opened 27 Dec 2026)
inc0,inc1=50400,51400
def tax26(x):return .10*min(x,12400)+.12*max(0,min(x,50400)-12400)+.22*max(0,x-50400)
ex=tax26(inc1)-tax26(inc0);assert round(tax26(inc0))==5800 and round(ex)==220
EPS.append(dict(slug='raise-into-a-higher-bracket',kind='table',skin='graph',icon='🧾',title=['Your raise hits the','22% tax bracket'],sub='US federal income tax, 2026',
 rows=[('Your old pay','same tax'),('Your raise',usd(inc1-inc0)),('Tax on it',usd(ex)),('You keep',usd(inc1-inc0-ex))],end='Only the raise pays 22%.',
 steps=[('Your raise puts you in the twenty-two percent tax bracket. Did you just lose money?',['title']),('No. Your old pay is taxed the same as before.',['v0'],.35),('Only the thousand dollar raise gets the higher rate.',['v1'],.3),('Two hundred and twenty goes to tax.',['v2'],.1),('You keep seven hundred and eighty.',['v3','c3'],.2),('The higher rate only touches the new money.',['end'],0)],
 cap="A higher tax bracket only applies to the income above its line, not to everything you earn.\n\nExample: a single filer whose taxable income goes from $50,400 to $51,400. Source: IRS, federal tax brackets for 2026. State and payroll taxes aren't included, and some credits and benefits shrink as income rises. General information, not financial advice. Voice and hand made with AI.\n\n#taxes #taxbrackets #payraise"))
wk=[(n,n*(n+1)//2) for n in(4,13,26,52)];assert [v for _,v in wk]==[10,91,351,1378] and 49+50+51+52==202
EPS.append(dict(slug='one-dollar-more-each-week',kind='table',skin='legal',icon='🗓️',title=['Save $1 this week,','$2 next week'],sub='and $1 more every week after',
 rows=[(f'Week {n}',usd(v)) for n,v in wk],end='Most of it comes late.',
 steps=[('Save one dollar this week, two dollars next week, and one more every week after.',['title','sub']),('After four weeks, you have ten dollars.',['v0'],.4),('Thirteen weeks, ninety-one.',['v1'],.4),('Halfway through the year, three hundred and fifty-one.',['v2'],.45),('And after a full year? One thousand, three hundred and seventy-eight.',['v3','c3'],.35),('Most of it comes in the second half.',['end'],0)],
 cap="The start is easy and the end isn't: the last four weeks add up to $202.\n\nIt also works backwards. Put away $52 the first week and count down, and the total is the same.\n\nNo interest included. General information, not financial advice. Voice and hand made with AI.\n\n#savingschallenge #newyear #money"))
# ---------- 30 Dec 2026 batch: inflation led (156 and 190 reach), so four reels on money that quietly shrinks, one percent trap, one new idea ----------
gb=[100,108,108*1.04,108*1.04*1.02];assert [round(x) for x in gb]==[100,108,112,115]
EPS.append(dict(slug='inflation-fell-prices-did-not',kind='bars',skin='ledger',icon='🛒',title=['Inflation fell.','Did prices?'],sub='a $100 grocery bill, year by year',
 bars=[(l,usd(v),v) for l,v in zip(('Start','8% year','4% year','2% year'),gb)],end='The bill never fell.',
 steps=[('Inflation fell from eight percent to two. So did prices come down?',['title']),('Start with a hundred dollar grocery bill.',['b0','v0'],.1),('Eight percent makes it a hundred and eight.',['b1','v1'],.05),('Four percent, a hundred and twelve.',['b2','v2'],.05),('Two percent, almost a hundred and fifteen.',['b3','v3','c3'],0),('Inflation fell every year. The bill never did.',['end'],.4)],
 cap="Inflation is the speed, not the price. When it falls, prices are still going up, just more slowly. For prices to come down, inflation has to go below zero.\n\nExample rates. General information, not financial advice. Voice and hand made with AI.\n\n#inflation #groceries #costofliving"))
YR=365.25*86400;ls=(1e3/60,1e6/86400,1e9/YR,1e12/YR);assert round(ls[0])==17 and round(ls[1])==12 and round(ls[2])==32 and round(ls[3],-3)==32000
EPS.append(dict(slug='one-dollar-every-second',kind='table',skin='graph',icon='⏱️',title=['You spend $1','every second'],sub='how long until it runs out?',
 rows=[('$1,000','17 minutes'),('$1 million','12 days'),('$1 billion','32 years'),('$1 trillion','32,000 years')],end='Not even close.',
 steps=[('You spend one dollar every second. How long does the money last?',['title']),('A thousand dollars is gone in seventeen minutes.',['v0'],.4),('A million lasts about twelve days.',['v1'],.4),('A billion lasts about thirty-two years.',['v2','c2'],.35),('And a trillion? Around thirty-two thousand years.',['v3'],.4),('A million and a billion are not even close.',['end'],.3)],
 cap="The words sound alike, so the gap is easy to miss. A billion is a thousand millions.\n\nHow long did you think a billion would last?\n\nRounded, spending day and night without a break. General information, not financial advice. Voice and hand made with AI.\n\n#moneyfacts #billion #math"))
pa,pb=400/16,400/14;up=pb/pa-1;assert round(pa)==25 and round(pb,1)==28.6 and round(up*100,1)==14.3
EPS.append(dict(slug='same-price-smaller-bag',kind='choice',skin='legal',icon='🛍️',title=['Same price,','smaller bag'],sub='what you pay for each ounce',
 optmax=300,opts=[('🍿','Old bag','16 oz for $4',f'{pa:.0f}¢'),('🍿','New bag','14 oz for $4',f'{pb:.1f}¢')],end=f'{up*100:.0f}% more',
 steps=[("The price didn't change, but the bag got smaller.",['title']),('The old bag had sixteen ounces for four dollars.',['u0'],.3),("That's twenty-five cents an ounce.",['v0'],.25),('The new bag has fourteen ounces, for the same four dollars.',['u1'],.3),("That's almost twenty-nine cents an ounce.",['v1','c1'],.25),('You pay fourteen percent more, and the price tag never moved.',['end'],.2)],
 cap="It has a name: shrinkflation. Taking 12.5% out of the bag works out as a 14.3% higher price for every ounce. The price per ounce shows it, even when the price tag doesn't.\n\nWhat has shrunk where you shop?\n\nExample sizes and prices. General information, not financial advice. Voice and hand made with AI.\n\n#shrinkflation #groceries #inflation"))
# US CPI-U, all items, not seasonally adjusted: Nov 2020 260.229, Nov 2026 336.040 (bls.gov historical table, opened 30 Dec 2026)
c20,c26=260.229,336.040;left=100*c20/c26;cost=100*c26/c20;assert round(left)==77 and round(cost)==129
EPS.append(dict(slug='hundred-dollars-from-2020',kind='grid',skin='kraft',icon='💵',title=['$100 you kept','since 2020'],sub='what it still buys in 2026',lost=100-round(left),end=f'{usd(left)} left',
 steps=[('You put a hundred dollars in a drawer in twenty twenty.',['title']),('Since then, US prices have gone up twenty-nine percent.',['sub'],.4),("It's as if twenty-three of those dollars disappeared.",['g0','g1','g2'],.05),('Your hundred now buys what seventy-seven bought back then.',['end','endc'],.3),('And nobody touched the drawer.',[])],
 cap="All hundred dollars are still there. They just buy less than they did.\n\nMeasured with average US consumer prices from November 2020 to November 2026. Source: US Bureau of Labor Statistics, CPI-U. Your own prices may have moved more or less. General information, not financial advice. Voice and hand made with AI.\n\n#inflation #cash #money"))
av=(100-50)/2;fin=100*2*.5;assert av==25 and fin==100
EPS.append(dict(slug='averaged-25-percent-made-nothing',kind='table',skin='ledger',icon='🎢',title=['Average: +25%.','You made $0.'],sub='two years, starting with $100',
 rows=[('Start','$100'),('Year 1: +100%','$200'),('Year 2: -50%',usd(fin)),('Average',f'+{av:.0f}% a year')],end='Same $100.',
 steps=[('Your money averaged twenty-five percent a year, and you made nothing. How?',['title']),('Start with a hundred dollars.',['v0'],.3),('Year one, it doubles to two hundred.',['v1'],.45),('Year two, it drops by half. Back to a hundred.',['v2','c2'],.5),('Up a hundred, down fifty. The average is plus twenty-five.',['v3'],.5),('The average looks great. Your money never moved.',['end'],.4)],
 cap="A simple average ignores that each year starts from a different amount. Counted with compounding, the growth here is 0% a year.\n\nExample numbers only. Real returns go up and down and aren't guaranteed. General information, not financial advice. Voice and hand made with AI.\n\n#moneyfacts #math #investing101"))
hp=[(y,1500/1.03**y) for y in(0,10,20,30)];assert [round(v) for _,v in hp]==[1500,1116,831,618]
EPS.append(dict(slug='house-payment-that-shrinks',kind='bars',skin='graph',icon='🏡',title=['The mortgage','that shrinks'],sub="fixed at $1,500, in today's money",
 bars=[('Now' if y==0 else f'{y} years',usd(v),v) for y,v in hp],end='The bill never changed.',
 steps=[('Inflation makes almost everything cost more. But not this.',['title']),('A fixed mortgage payment. Fifteen hundred a month.',['b0','v0'],.1),('In ten years, it feels like eleven hundred.',['b1','v1'],.05),('In twenty, about eight thirty.',['b2','v2'],0),('In thirty, just over six hundred.',['b3','v3','c3'],0),('The bill never changed. The dollars got smaller.',['end'],.3)],
 cap="You still pay $1,500 every month. If prices and pay rise, that same $1,500 is a smaller part of your life.\n\nThis uses 3% inflation every year as an example, and only the fixed loan payment. Property tax, insurance and repairs can still go up, and pay doesn't always keep pace. General information, not financial advice. Voice and hand made with AI.\n\n#mortgage #inflation #money"))
if __name__=='__main__':
    for e in EPS:print(e['slug'],e.get('rows') or e.get('bars') or e.get('opts'),e.get('end'))
