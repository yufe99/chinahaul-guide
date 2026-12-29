import json
# Core pages: home, tools, pricing, legal.
VISA_FREE = ["France","Germany","Spain","Italy","Netherlands","Switzerland","Ireland","Hungary","Austria","Belgium","Luxembourg","Australia","New Zealand","Poland","Portugal","Greece","Cyprus","Slovenia","Slovakia","Norway","Finland","Denmark","Iceland","Monaco","Liechtenstein","Andorra","South Korea","Bulgaria","Romania","Croatia","Montenegro","North Macedonia","Malta","Estonia","Latvia","Japan","Brazil","Argentina","Chile","Peru","Uruguay","Saudi Arabia","Oman","Kuwait","Bahrain","Russia","Sweden","Canada","United Kingdom"]
TRANSIT57 = ["Albania","Argentina","Australia","Austria","Belarus","Belgium","Bosnia and Herzegovina","Brazil","Brunei","Bulgaria","Canada","Chile","Croatia","Cyprus","Czech Republic","Denmark","Estonia","Finland","France","Germany","Greece","Hungary","Iceland","Indonesia","Ireland","Italy","Japan","Kyrgyzstan","Latvia","Lithuania","Luxembourg","Malta","Mexico","Monaco","Montenegro","Netherlands","New Zealand","North Macedonia","Norway","Poland","Portugal","Qatar","Romania","Russia","Serbia","Singapore","Slovakia","Slovenia","South Korea","Spain","Sweden","Switzerland","Ukraine","United Arab Emirates","United Kingdom","United States","Vietnam"]

CORE = [
dict(slug="/", wide=True, schema="WebSite",
 title="China Haul Guide: What to Buy in China, Tax Refunds & Visa-Free Shopping",
 desc="Plan a China haul: free tax refund calculator, empty-suitcase checklist, visa-free checker, city shopping guides and what Chinese brands are actually cheaper in China.",
 h1="The China haul, planned properly",
 sub="Arrive with an empty suitcase, leave with Chinese electronics, beauty and fashion — and get about 9% back at the airport. Free tools, city guides and policy explainers, with dated figures.",
 body="""
<p>A <strong>China haul</strong> is the trip a growing number of foreign visitors now film and post: fly in with a half-empty suitcase, shop Chinese brands — drones and gimbals, AI glasses, skincare, sportswear, blind boxes, tea and silk — then unpack it all on camera back home. Chinese state media picked the term up in autumn 2026, and the behaviour behind it is measurable even if the viral view counts are not: China's National Immigration Administration reported 22.91 million foreign entries in the first half of 2026, up 20.4% year on year, 77.7% of them visa-free; the State Taxation Administration reported departure-tax-refund claimants up 366% over the same period (official figures reported in 2026; entries count repeat crossings, not unique tourists).</p>
<p>Three policy changes made the haul practical. First, <a href="/policy/china-visa-free-entry-explained/">30-day visa-free entry</a> now covers ordinary passports from 49 countries and was extended on 1 December 2026 to run until 31 December 2028. Second, the <a href="/policy/china-departure-tax-refund-explained/">departure tax refund</a> minimum dropped to ¥200 in one store on one day, so ordinary shopping — not just luxury — qualifies for roughly 9% back. Third, foreign bank cards now link to <a href="/policy/alipay-wechat-pay-for-foreigners/">Alipay and WeChat Pay</a>, so paying is no longer the hard part.</p>
<h2>Start with the free tools</h2>
<div class="grid">
<div class="card"><h3><a href="/tools/china-tax-refund-calculator/">Tax refund calculator</a></h3><p>Enter what you spent and see the realistic refund after the agency fee — about 9% on most goods, about 6% on 9%-VAT goods — plus whether you clear the ¥200 minimum.</p></div>
<div class="card"><h3><a href="/tools/empty-suitcase-checklist/">Empty-suitcase checklist</a></h3><p>Build a printable packing-and-shopping list by city, trip length, budget and the categories you care about.</p></div>
<div class="card"><h3><a href="/tools/china-visa-free-checker/">Visa-free checker</a></h3><p>Check whether your passport is on the 49-country 30-day list or the 57-country 240-hour transit list.</p></div>
</div>
<h2>Where people shop</h2>
<p>Shenzhen's Huaqiangbei is the electronics capital — local reporting put foreign buyers there at roughly 8,000 a day in 2026. Shanghai is fashion, beauty and tailoring; Guangzhou mixes sportswear flagships with wholesale districts; Beijing, Chengdu, Chongqing, Suzhou and Yiwu each have a specialty. Our <a href="/cities/">city guides</a> say what each place is actually good for, and what to skip.</p>
<div class="grid">
<div class="card"><h3><a href="/cities/shenzhen-huaqiangbei-shopping-guide/">Shenzhen &amp; Huaqiangbei</a></h3><p>Drones, gimbals, AI glasses, phones and components.</p></div>
<div class="card"><h3><a href="/cities/shanghai-shopping-guide/">Shanghai</a></h3><p>Chinese fashion labels, C-beauty, tailoring, Pop Mart.</p></div>
<div class="card"><h3><a href="/cities/guangzhou-shopping-guide/">Guangzhou</a></h3><p>Sportswear, designer streets and wholesale markets.</p></div>
<div class="card"><h3><a href="/cities/">All city guides</a></h3><p>Beijing, Chongqing, Chengdu, Suzhou and Yiwu too.</p></div>
</div>
<h2>What is actually cheaper in China?</h2>
<p>Chinese brands, mostly. One dated comparison (official stores, checked 11 September 2026) put a DJI Osmo Pocket 3 at ¥2,399 in China versus US$439 in the US — about 24% more abroad before any refund. Songmont bags were reported 28–66% more expensive outside China. Imported Western brands are often the same price or more, and an iPhone can be cheaper at home. Our <a href="/categories/">category guides</a> separate the real gaps from the hype, and the <a href="/blog/">blog</a> tracks the long-tail questions — instant-refund stores by city, personal-shopper costs, what not to bring home.</p>
<div class="note"><strong>Honest numbers policy.</strong> You will see claims that #ChinaHaul passed 100 million TikTok views. That figure comes from secondary reporting and cannot be audited, so we do not size anything on it. Figures on this site carry a date and a source type — official statistic, dated price check, or labelled estimate.</div>
<h2>Haul Pass — $14.99 for 45 days</h2>
<p>The 45-day Haul Pass ($14.99, one payment, no auto-renewal): printable field-guide checklists, one-day itinerary print sheets, a tax-refund form checklist with tracker template, and a China-vs-home price-check worksheet. Checkout is <strong>live</strong> — see <a href="/pricing/">pricing</a> for exactly what is free today and what the pass includes. Everything on this page works without paying anything, and nothing already published will be paywalled.</p>
<h2>More on the way</h2>
<p>Planned expansion: instant-refund store maps by city, a China-vs-home price database for repeat buyers and creators, and personal-shopper matching. If you want one of those first, tell us at hello@chinahaul.guide.</p>
""",
 faq=[("What is a China haul?","A shopping trip to China built around Chinese brands: visitors arrive with spare suitcase space, buy electronics, beauty, fashion and collectibles, claim the departure tax refund, and often film the unboxing at home."),
      ("Is shopping in China actually cheaper?","For Chinese brands, often yes — documented gaps include DJI cameras and Songmont bags, before the roughly 9% tax refund. Imported Western brands are frequently the same price or more expensive than at home."),
      ("Do I need a visa to shop in China?","Ordinary passport holders from 49 countries can enter visa-free for up to 30 days under a policy extended to 31 December 2028. Nationals of 57 countries can use 240-hour visa-free transit with an onward ticket to a third country. Check the checker tool and confirm with official sources.")]),

dict(slug="/tools/", schema="CollectionPage",
 title="Free China Shopping Tools: Tax Refund Calculator, Checklist, Visa Checker",
 desc="Three free tools for a China haul: departure tax refund calculator, empty-suitcase checklist generator and visa-free eligibility checker.",
 h1="Free China haul tools",
 sub="No sign-up, nothing uploaded — every tool runs in your browser.",
 crumb=[("Home","/"),("Tools","")],
 body="""
<div class="grid">
<div class="card"><h3><a href="/tools/china-tax-refund-calculator/">China tax refund calculator</a></h3><p>Estimate your departure tax refund: 11% or 8% gross, about 9% or 6% net after the roughly 2% agency fee, with the ¥200 same-store minimum checked for you.</p></div>
<div class="card"><h3><a href="/tools/empty-suitcase-checklist/">Empty-suitcase checklist generator</a></h3><p>Pick a city, trip length, budget and categories; get a printable list covering documents, payment setup, shopping targets and refund paperwork.</p></div>
<div class="card"><h3><a href="/tools/china-visa-free-checker/">Visa-free eligibility checker</a></h3><p>49 countries get 30 days visa-free; 57 get 240-hour transit. Find out which list your passport is on.</p></div>
</div>
<p>These tools use the rules as reported in December 2026. They are planning aids, not official determinations — the store, the refund agency and the border officer make the real decisions.</p>
""",
 faq=[("Are the ChinaHaul tools free?","Yes. The tax refund calculator, empty-suitcase checklist and visa-free checker are free, need no sign-up, and run in your browser — nothing you type is uploaded."),
      ("Which tool should I use first?","Check visa-free eligibility first, then estimate your tax refund, then build the checklist. Entry rules decide whether the trip works at all.")]),

dict(slug="/tools/china-tax-refund-calculator/", schema="WebApplication",
 title="China Tax Refund Calculator: How Much Do You Get Back?",
 desc="Calculate your China departure tax refund: ¥200 minimum, 11%/8% gross rates, about 9%/6% net after the agency fee, cash cap ¥20,000.",
 h1="China departure tax refund calculator",
 sub="Most goods refund about 9% net. Check your basket before you queue at the airport.",
 crumb=[("Home","/"),("Tools","/tools/"),("Tax refund calculator","")],
 body="""
<div class="card">
<label for="amount">Total spent in one store on one day (¥)</label>
<input id="amount" type="number" min="0" step="1" value="2399">
<label for="rate">Goods type</label>
<select id="rate">
<option value="11">Most goods — 13% VAT, 11% gross refund</option>
<option value="8">9% VAT goods (e.g. some food, books, agricultural goods) — 8% gross refund</option>
</select>
<label for="fx">Your currency: 1 unit = how many yuan? (optional, for conversion)</label>
<input id="fx" type="number" min="0" step="0.01" placeholder="e.g. 7.2 for USD">
<div class="result" id="out" aria-live="polite"></div>
</div>
<h2>How the refund actually works</h2>
<p>China's departure tax refund returns part of the VAT included in the price when a foreign visitor (or a resident of Hong Kong, Macao or Taiwan) takes eligible goods out of mainland China unused. Since 27 April 2025 the minimum is <strong>¥200 spent in the same store on the same day</strong>, down from ¥500, which is what turned ordinary shopping into refundable shopping. The gross refund rate is 11% for goods taxed at 13% VAT and 8% for goods taxed at 9%; the refund agency typically keeps about 2% of the invoice value, so the realistic net is <strong>about 9% or about 6%</strong>. The fee is set locally and can vary — treat the calculator output as an estimate, not a quote.</p>
<p>Other rules that catch people out: you must have been in mainland China for no more than 183 consecutive days; goods must leave with you unused within 90 days of purchase (28 days if you used instant refund); cash refunds are capped at ¥20,000, with larger amounts paid by bank transfer; and the store must be a designated tax-refund store that issues you the refund application form — a normal receipt is not enough. Around 14,000 stores participated as of May 2026 reporting.</p>
<p>Worked example: a DJI Osmo Pocket 3 at ¥2,399 (official-store price checked 11 September 2026) at the 11% rate refunds ¥263.89 gross, about ¥215.91 net after a 2% fee — an effective price near ¥2,183 before you compare it with the US$439 US price.</p>
<p>Read the full explainer: <a href="/policy/china-departure-tax-refund-explained/">departure tax refund explained</a>, or how <a href="/policy/instant-tax-refund-explained/">instant refund</a> pays you in the store instead of at the airport.</p>
<script>
function calc(){
 var a=parseFloat(document.getElementById('amount').value)||0;
 var r=parseFloat(document.getElementById('rate').value);
 var fx=parseFloat(document.getElementById('fx').value)||0;
 var out=document.getElementById('out');
 if(a<200){out.innerHTML='<strong>Below the ¥200 minimum.</strong> Spend at least ¥200 in the same store on the same day to qualify. You are ¥'+(200-a).toFixed(0)+' short.';return;}
 var gross=a*r/100, fee=a*0.02, net=gross-fee;
 var s='Estimated net refund<br><span class="big">¥'+net.toFixed(2)+'</span><br>Gross refund at '+r+'%: ¥'+gross.toFixed(2)+' · agency fee at about 2%: ¥'+fee.toFixed(2)+'<br>Effective price after refund: ¥'+(a-net).toFixed(2);
 if(fx>0){s+='<br>Net refund in your currency: about '+(net/fx).toFixed(2)+' units at your rate.';}
 if(net>20000){s+='<br><strong>Note:</strong> refunds above ¥20,000 are paid by bank transfer, not cash.';}
 out.innerHTML=s;
}
['amount','rate','fx'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
calc();
</script>
""",
 howto=[("Spend ¥200 or more in one designated store on one day","The minimum since 27 April 2025 is ¥200 in the same store on the same day; below that, no refund form is issued."),
      ("Ask for the refund application form at the till","The store must be a designated tax-refund store. A normal receipt is not enough — keep the form and invoice together."),
      ("Keep the goods unused and leave within 90 days","Goods must leave mainland China with you unused within 90 days of purchase (28 days for instant refund)."),
      ("Get customs to stamp your forms before check-in","At the airport, customs inspection comes before you check your luggage; officers verify the goods match the forms and stamp them."),
      ("Claim at the refund counter airside","Present the stamped forms and passport. Expect about 9% net on most goods (11% gross minus the roughly 2% agency fee); cash is capped at ¥20,000.")],
 faq=[("What is the minimum spend for a China tax refund?","¥200 in the same store on the same day, since 27 April 2025. Below that, no refund form is issued."),
      ("Why is my refund 9% and not 11%?","11% is the gross rate for 13%-VAT goods. The refund agency typically deducts about 2% of the invoice value, leaving roughly 9% net. For 9%-VAT goods the figures are 8% gross and about 6% net."),
      ("Can I get the refund in cash?","Yes, up to ¥20,000. Larger refunds are paid by bank transfer. Instant-refund stores can pay you in store against a card pre-authorisation.")]),

dict(slug="/tools/empty-suitcase-checklist/", schema="WebApplication",
 title="Empty-Suitcase Checklist Generator for a China Haul",
 desc="Generate a printable China shopping checklist by city, trip length, budget and category — documents, payments, shopping targets and tax refund paperwork.",
 h1="Empty-suitcase checklist generator",
 sub="Tell it where you are going and what you want; print the list before you fly.",
 crumb=[("Home","/"),("Tools","/tools/"),("Checklist","")],
 body="""
<div class="card noprint">
<label for="city">Main shopping city</label>
<select id="city"><option>Shanghai</option><option>Shenzhen</option><option>Guangzhou</option><option>Beijing</option><option>Chongqing</option><option>Chengdu</option><option>Suzhou</option><option>Yiwu</option></select>
<label for="days">Trip length (days)</label>
<input id="days" type="number" min="1" max="30" value="5">
<label for="budget">Shopping budget (¥)</label>
<input id="budget" type="number" min="0" step="100" value="5000">
<label>Categories you care about</label>
<div id="cats">
<label style="font-weight:400"><input type="checkbox" value="electronics" checked style="width:auto"> Electronics &amp; cameras</label>
<label style="font-weight:400"><input type="checkbox" value="beauty" checked style="width:auto"> C-beauty &amp; skincare</label>
<label style="font-weight:400"><input type="checkbox" value="fashion" style="width:auto"> Chinese fashion &amp; sportswear</label>
<label style="font-weight:400"><input type="checkbox" value="collectibles" style="width:auto"> Pop Mart &amp; blind boxes</label>
<label style="font-weight:400"><input type="checkbox" value="tea" style="width:auto"> Tea, silk &amp; gifts</label>
<label style="font-weight:400"><input type="checkbox" value="home" style="width:auto"> Household gadgets</label>
</div>
<p><button class="btn" onclick="build()">Build my checklist</button>
<button class="btn ghost" onclick="window.print()">Print</button></p>
</div>
<div id="list" aria-live="polite"></div>
<h2>Why the empty suitcase works</h2>
<p>The haul format works because the savings concentrate in Chinese brands and in categories where China is the factory floor: cameras and gimbals, AI wearables, skincare, sportswear and small gadgets. The checklist generator therefore front-loads the boring enablers — passport validity, payment apps linked to a foreign card, an eSIM or roaming plan, and knowing which stores issue tax-refund forms — because a ¥200-plus basket in a non-participating store refunds exactly nothing. It also reserves suitcase volume by category: electronics are dense and valuable, fashion is bulky, tea and gifts are fragile.</p>
<p>Budget sanity check: at about 9% net refund, a ¥5,000 basket returns roughly ¥450 if every purchase qualifies and you complete the airport process. Use the <a href="/tools/china-tax-refund-calculator/">refund calculator</a> per store, and read <a href="/policy/what-you-cannot-bring-home/">what you cannot bring home</a> before buying anything restricted, perishable or counterfeit-adjacent.</p>
<script>
var CITY={'Shanghai':'Nanjing Road and Xintiandi for fashion and beauty; ask each store if it issues tax-refund forms before paying.',
'Shenzhen':'Huaqiangbei electronics markets; compare three stalls, test the device in store, keep the invoice.',
'Guangzhou':'Beijing Road sportswear flagships and Dongshankou designer streets; wholesale districts need minimum quantities.',
'Beijing':'Wangfujing and Silk Street area; tailoring and cashmere need fitting time, order early in the trip.',
'Chongqing':'Herbal tea, hotpot bases and cultural goods; check food import rules for your home country.',
'Chengdu':'Tea, snacks and local designer labels; leave room for gifts.',
'Suzhou':'Silk, embroidery fans and Pingjiang Road crafts; fragile — pack in the middle of the suitcase.',
'Yiwu':'Small commodities and museum-style goods; wholesale minimums apply, bring a list and a translator app.'};
var CAT={'electronics':['DJI / Insta360 camera or gimbal — compare the China price with home first','AI glasses or smart band — check language and app region support','Power bank with clear capacity marking (airline rules)','Spare cables, cases and mounts — cheap in China, annoying to source at home'],
'beauty':['C-beauty bestsellers (e.g. Proya, Winona, Florasis, Flower Knows, Judydoll)','Sheet masks and sunscreen — check expiry dates','Shade-match in store; return trips are not possible'],
'fashion':['Anta / Li-Ning sneakers — try sizes, Chinese sizing runs small','New-Chinese-style clothing','Songmont or local designer bag — documented 28-66% gaps abroad'],
'collectibles':['Pop Mart blind boxes — buy full sets only if you accept duplicates','Check the box seal and keep receipts for customs value'],
'tea':['Tea from a reputable shop with sealed packaging','Silk scarf or pillowcase — check fibre content label','Porcelain — hand-carry or ask for export packing'],
'home':['Small kitchen and cleaning gadgets — check voltage and plug type for home','Smart-home devices — check app region locks before buying']};
function build(){
 var city=document.getElementById('city').value;
 var days=parseInt(document.getElementById('days').value)||5;
 var budget=parseFloat(document.getElementById('budget').value)||0;
 var cats=[].slice.call(document.querySelectorAll('#cats input:checked')).map(function(x){return x.value;});
 var refund=Math.round(budget*0.09);
 var items=['Passport (6+ months validity is a common airline requirement — check yours)',
 'Visa check: 30-day visa-free list or 240-hour transit — use the visa-free checker',
 'Alipay and/or WeChat Pay installed, foreign Visa/Mastercard linked, small test payment planned',
 'eSIM or roaming sorted; offline maps and translator downloaded',
 'Empty suitcase space reserved; a foldable duffel for overflow',
 'Card for instant-refund pre-authorisation, if you plan to use it'];
 var shop=['City focus: '+CITY[city]];
 cats.forEach(function(c){CAT[c].forEach(function(i){shop.push(i);});});
 if(days<=3)shop.push('Short trip: shop on day 1-2, keep the last day for refund paperwork and packing.');
 if(days>=7)shop.push('Longer trip: split shopping across cities; remember refund goods must leave unused within 90 days of purchase.');
 var paper=['At each store: ask "tax refund?" before paying; basket must reach ¥200 in one store on one day',
 'Keep the refund application form, invoice and receipts together in hand luggage',
 'Do not use or wear refund goods before departure',
 'At the airport: customs verification first, then the refund counter — arrive early',
 'Estimated refund if the full ¥'+budget.toLocaleString()+' qualifies: about ¥'+refund.toLocaleString()+' (roughly 9% net)'];
 function ul(t,arr){return '<h3>'+t+'</h3><ul class="checklist">'+arr.map(function(i){return '<li><label style="font-weight:400;margin:0"><input type="checkbox">'+i+'</label></li>';}).join('')+'</ul>';}
 document.getElementById('list').innerHTML='<div class="card"><h2 style="margin-top:0">Your '+city+' haul checklist ('+days+' days, ¥'+budget.toLocaleString()+')</h2>'+ul('Before you fly',items)+ul('Shopping targets',shop)+ul('Tax refund paperwork',paper)+'</div>';
}
build();
</script>
""",
 howto=[("Pick your main shopping city","Choose the city you will shop in most; the list adds that city's focus districts and traps."),
      ("Set trip length and budget","Days and budget shape the list, including an estimated refund of roughly 9% if the full budget qualifies."),
      ("Tick the categories you care about","Electronics, beauty, fashion, collectibles, tea and gifts, or household gadgets — each adds its own targets."),
      ("Build, print, and tick items off","The checklist covers before-you-fly setup, shopping targets and tax-refund paperwork. Print it before departure.")],
 faq=[("Is the checklist generator free?","Yes — free, no sign-up, and it runs in your browser. Nothing you enter is uploaded."),
      ("What does the checklist cover?","Documents and payment setup before you fly, shopping targets by city and category, and the tax-refund paperwork sequence for the airport.")]),

dict(slug="/tools/china-visa-free-checker/", schema="WebApplication",
 title="China Visa-Free Checker: 30-Day List and 240-Hour Transit",
 desc="Check if your passport qualifies for China's 30-day visa-free entry (49 countries, to 31 Dec 2028) or 240-hour visa-free transit (57 countries).",
 h1="China visa-free eligibility checker",
 sub="Two different policies, two different lists. Find yours — then confirm with an official source.",
 crumb=[("Home","/"),("Tools","/tools/"),("Visa-free checker","")],
 body=f"""
<div class="card">
<label for="country">Your passport country</label>
<input id="country" list="countries" placeholder="Start typing, e.g. United Kingdom">
<datalist id="countries">{''.join(f'<option value="{c}">' for c in sorted(set(VISA_FREE+TRANSIT57+["United States","India","South Africa","Philippines","Thailand","Malaysia","Singapore","Vietnam","Indonesia"])))}</datalist>
<div class="result" id="out" aria-live="polite">Pick a country to see which policy applies.</div>
</div>
<div class="note"><strong>Planning aid only.</strong> This checker reflects the lists as announced on 1 December 2026 (30-day policy) and 20 August 2026 (240-hour transit). Admission is decided by border officers, airlines check documents before boarding, and rules change. Always confirm on an official Chinese consular or National Immigration Administration page before booking.</div>
<h2>The two policies, briefly</h2>
<p><strong>30-day unilateral visa-free entry</strong> covers ordinary passport holders from 49 countries — most of Europe including the United Kingdom, plus Canada, Australia, New Zealand, Japan, South Korea, Brazil and others — for tourism, business, visiting family or friends, exchanges and transit. On 1 December 2026 the policy was extended to 24:00 on 31 December 2028. The stay is up to 30 calendar days counted from the day after entry. Brunei passport holders are also covered under a separate arrangement with no announced end date, which is why some official FAQs say 50 countries. The United States and India are <em>not</em> on this list.</p>
<p><strong>240-hour (10-day) visa-free transit</strong> covers 57 countries including the United States, and works differently: you must be travelling from one country or region through mainland China to a <em>different</em> third country or region, hold a confirmed onward ticket with date and seat, enter through one of 65 designated ports, and stay within the permitted areas of the 24 provinces in the scheme. A return ticket to where you came from does not qualify. Hong Kong, Macao and Taiwan count as separate regions for the third-country rule in the way the policy is commonly applied — verify your exact routing officially.</p>
<p>Full explainers: <a href="/policy/china-visa-free-entry-explained/">visa-free entry explained</a> and <a href="/policy/240-hour-transit-visa-explained/">240-hour transit explained</a>.</p>
<script>
var VF={json.dumps(VISA_FREE)}, TR={json.dumps(TRANSIT57)};
function check(){{
 var v=document.getElementById('country').value.trim().toLowerCase();
 var out=document.getElementById('out');
 if(!v){{out.textContent='Pick a country to see which policy applies.';return;}}
 function has(list){{return list.some(function(c){{return c.toLowerCase()===v;}});}}
 var name=v.replace(/\\b\\w/g,function(m){{return m.toUpperCase();}});
 if(has(VF)){{out.innerHTML='<strong>'+name+': on the 30-day visa-free list.</strong> Ordinary passport holders can enter for tourism and shopping for up to 30 days, under the policy extended to 31 December 2028. Confirm officially before booking.';}}
 else if(has(TR)){{out.innerHTML='<strong>'+name+': not on the 30-day list, but on the 240-hour transit list.</strong> You need an onward ticket to a different third country or region, entry through a designated port, and a stay within permitted areas. Confirm officially before booking.';}}
 else{{out.innerHTML='<strong>'+name+' is on neither list in this checker.</strong> You will most likely need a visa, or another specific arrangement (for example mutual visa-exemption agreements not covered here). Check an official consular source.';}}
}}
document.getElementById('country').addEventListener('input',check);
</script>
""",
 faq=[("Can US citizens enter China visa-free?","Not under the 30-day unilateral policy — the United States is not on that list. US ordinary passport holders are on the 57-country 240-hour transit list, which requires an onward ticket to a third country or region."),
      ("How long is the 30-day stay counted?","Up to 30 calendar days counted from the day after entry, for the listed purposes including tourism."),
      ("When does the visa-free policy end?","The 49-country policy was extended on 1 December 2026 to run until 24:00 on 31 December 2028. That is the policy window, not a two-year stay.")]),

dict(slug="/pricing/", schema="WebPage",
 title="Pricing: Free Tools and the 45-Day Haul Pass",
 desc="ChinaHaul.guide guides and tools are free. The 45-day Haul Pass is $14.99, one payment, no auto-renewal, with a 14-day refund while unused.",
 h1="Pricing",
 sub="Guides and tools are free, no account needed. The Haul Pass is $14.99 for 45 days, one payment, no auto-renewal, with a 14-day refund while unused.",
 crumb=[("Home","/"),("Pricing","")],
 body="""
<div class="price-grid">
<div class="card"><span class="tag">Live now</span><h3>Free</h3><p class="price">$0</p>
<ul><li>Tax refund calculator</li><li>Empty-suitcase checklist generator</li><li>Visa-free eligibility checker</li>
<li>All city, category, policy and blog guides</li><li>No sign-up required</li></ul>
<p><a class="btn" href="/tools/">Use the free tools</a></p></div>
<div class="card"><span class="tag">Best value for one trip</span><h3>Haul Pass, 45 days</h3>
<p class="price">$14.99 <small>one payment, no auto-renewal</small></p>
<ul><li>Printable field-guide checklists (Huaqiangbei, Yiwu, Guangzhou, silk/pearl/jade checks)</li>
<li>One-day itinerary print sheets for six cities</li>
<li>Tax-refund form checklist and tracker template</li>
<li>China-vs-home price-check worksheet</li>
<li>45 days from payment; buying again stacks another 45 days</li>
<li>14-day refund while unused</li></ul>
<p><button class="btn" id="haul-pass-buy" disabled>Buy Haul Pass — $14.99</button></p>
<p id="haul-pass-status">One payment, 45 days, no auto-renewal. 14-day refund while unused. Everything else on this site is free today.</p>
<p>Sign in with Google, pay once, and the premium pack opens on your account page. No subscription and no auto-renewal — because a haul is one trip, not a lifestyle.</p></div>
<div class="card"><span class="tag">Planned</span><h3>Consult &amp; lead-gen</h3>
<p class="price">$29 <small>planned consult</small></p>
<ul><li>One-to-one haul planning call (planned)</li><li>Personal-shopper and guide referrals (planned)</li>
<li>Proxy-agent referrals for repeat buyers (planned)</li></ul>
<p>Until these launch, email hello@chinahaul.guide and we will tell you honestly whether we can help or point you elsewhere.</p></div>
</div>
<h2>How this site will make money</h2>
<p>Three ways, in the open. First, affiliate links to services travellers already need — eSIMs, attraction tickets, hotels — once those accounts exist; today there are no affiliate links on the site, and any future ones will be labelled. Second, the one-off Haul Pass above. Third, referral fees from vetted personal shoppers, guides and proxy agents. We do not sell counterfeit goods, replica spreadsheets or agent links for them, and we do not take payment for rankings in our guides.</p>
<p>Why not a monthly subscription? Because comparable travel products show visitors prefer a trip pass, and a one-time tourist has no reason to renew. A true recurring tier only makes sense for repeat proxy buyers, creators and resellers who need price and restock alerts — that is a possible later tier, not today's offer.</p>
""",
 faq=[("Can I buy the Haul Pass now?","Yes. Sign in with Google and buy the Haul Pass for $14.99 — one payment for 45 days, no auto-renewal, with a 14-day refund while unused. The free tools and guides are fully usable without buying anything."),
      ("What does the Haul Pass include?","45 days of the premium pack for $14.99, one payment: printable field-guide checklists, one-day itinerary print sheets, a tax-refund form checklist with tracker template, and a China-vs-home price-check worksheet. All published guides and tools stay free."),
      ("What is the refund policy?","14 days from purchase while the pass is unused (the premium pack has not been opened). See the refund policy page."),
      ("Will the Haul Pass auto-renew?","No. It is one payment of $14.99 for 45 days, with no auto-renewal and nothing to cancel."),
      ("Are there affiliate links on the site?","Not yet. When affiliate links are added they will be labelled, and they will not change guide rankings.")]),

dict(slug="/about/", schema="AboutPage",
 title="About ChinaHaul.guide",
 desc="An independent English-language guide to shopping in China: dated prices, policy explainers and free tools for the China haul trend.",
 h1="About ChinaHaul.guide",
 sub="Independent, dated, and allergic to invented numbers.",
 crumb=[("Home","/"),("About","")],
 body="""
<p>ChinaHaul.guide exists because the China haul went viral faster than the practical information did. Visitors can watch a hundred unboxings and still not know whether their passport gets them in visa-free, which stores issue tax-refund forms, whether a camera is actually cheaper in Shenzhen, or what customs will do with a suitcase of skincare at home.</p>
<p>Our editorial rules are simple. Policy facts cite the official announcement and its date. Prices carry the date they were checked and the store type they came from. Estimates are labelled estimates. Social-media view counts that cannot be audited — including the widely quoted 100-million-plus TikTok figure — are reported as claims, not used as evidence. When a category is not cheaper in China, we say so.</p>
<p>We are not affiliated with the Chinese government, any retailer, any shopping agent or any brand named here. Brand names appear because shoppers search for them; naming a brand is not an endorsement and not a partnership.</p>
<h2>What is live and what is planned</h2>
<p>Live today: free tools, policy explainers, city and category guides, field guides, a growing blog and optional Google sign-in. The $14.99 45-day Haul Pass is on sale now (one payment, no auto-renewal, 14-day refund while unused). Planned: consults, personal-shopper referrals and labelled affiliate links. The Haul Letter newsletter is planned too — its <a href="/newsletter/">waitlist</a> is open and stores your email only with your explicit consent. Planned features are marked planned everywhere they appear, including in our terms.</p>
<p>Corrections are welcome at hello@chinahaul.guide — especially dated price checks and policy changes we have missed.</p>
"""),

dict(slug="/contact/", schema="ContactPage",
 title="Contact ChinaHaul.guide",
 desc="Contact ChinaHaul.guide at hello@chinahaul.guide for corrections, partnerships and haul planning questions.",
 h1="Contact",
 sub="One inbox, read by a human.",
 crumb=[("Home","/"),("Contact","")],
 body="""
<p>Email: <a href="mailto:hello@chinahaul.guide">hello@chinahaul.guide</a></p>
<p>Useful things to send: a correction with a source and date; a price you actually paid, with city and store type; a policy change we have not caught; partnership proposals for eSIM, ticketing, hotels, personal shopping or proxy buying.</p>
<p>Things we cannot do: issue visas or refund forms, guarantee admission or refunds, source counterfeit or replica goods, or act as your customs broker. For those, use official channels — our <a href="/policy/">policy guides</a> point to them.</p>
<p>There is no contact form on this site, so email is the support desk. Account and Haul Pass questions: email from the address you signed in with. We aim to reply within a few working days.</p>
"""),

dict(slug="/terms/", schema="WebPage",
 title="Terms of Use — ChinaHaul.guide",
 desc="Terms for using ChinaHaul.guide: free guides and tools, the Haul Pass, no official status, dated information.",
 h1="Terms of use",
 sub="Plain terms for a free guide site and the one-payment Haul Pass.",
 crumb=[("Home","/"),("Terms","")],
 body="""
<h2>What this site is</h2>
<p>ChinaHaul.guide publishes independent shopping guides, policy explainers and free planning tools for visitors to China. It is not a government website, travel agency, retailer, shopping agent or law firm, and nothing here is legal, immigration, tax or customs advice.</p>
<h2>Information accuracy</h2>
<p>Policies, prices and store participation change. Content is dated, and figures are labelled as official statistics, dated price checks or estimates. You are responsible for confirming entry rules, refund eligibility, prices and import rules with official sources and the relevant store or authority before travelling or buying. Admission to China and approval of any tax refund are decided by the competent authorities, not by this site.</p>
<h2>Free features</h2>
<p>The tools and guides on this site are free and require no account. Google sign-in is optional and only needed for the Haul Pass premium pack.</p>
<h2>Haul Pass</h2>
<p>The Haul Pass is a digital premium pack: printable field-guide checklists, one-day itinerary print sheets, a tax-refund form checklist with tracker template, and a China-vs-home price-check worksheet. It costs <strong>$14.99 as a single payment for 45 days</strong> of access from payment (buying again stacks another 45 days). It is <strong>not a subscription and does not auto-renew</strong>; there is nothing to cancel. Checkout is live: sign in with Google and pay once to activate the pass on your account. Payment is processed by our payment provider (Waffo); card details are entered on their checkout, never on this site. Refunds follow our <a href="/refund-policy/">refund policy</a> (14 days while unused). Paid consults, personal-shopper referrals and affiliate links remain planned features and are not offered today.</p>
<h2>Acceptable use</h2>
<p>Do not scrape the site at a rate that degrades it for others, misrepresent our content as official guidance, or use the site to facilitate counterfeit trade or customs evasion. Short quotations with attribution and a link are welcome. If you violate this section, we may suspend or terminate your account and Haul Pass access without refund, block your access to the site, and report unlawful activity to the relevant authorities.</p>
<h2>Liability</h2>
<p>To the maximum extent permitted by law, we are not liable for losses arising from reliance on dated information, third-party services, or decisions made by border, customs, retail or refund authorities. Nothing in these terms limits liability that cannot be limited by law.</p>
<h2>Contact</h2>
<p>Questions about these terms: hello@chinahaul.guide.</p>
"""),

dict(slug="/privacy/", schema="WebPage",
 title="Privacy Policy — ChinaHaul.guide",
 desc="ChinaHaul.guide privacy: tools run in your browser, optional Google sign-in for the Haul Pass, payment via Waffo, the newsletter waitlist, and how email is handled.",
 h1="Privacy policy",
 sub="Short, because the site collects very little.",
 crumb=[("Home","/"),("Privacy","")],
 body="""
<h2>What we collect today</h2>
<p>The calculators, checklist generator and visa checker run entirely in your browser. Inputs you type into them are not sent to us or stored by us. There is no contact form on this site.</p>
<h2>Accounts and payments</h2>
<p>Sign-in is optional and uses Google: if you sign in we store your email address, display name and avatar URL, plus your Haul Pass entitlement (plan and expiry) so the premium pack can open on your account page. A signed session cookie keeps you signed in for up to 30 days. Haul Pass payment ($14.99, one payment, 45 days, no auto-renewal) is processed by Waffo on their hosted checkout; we never see or store your card details. We store the order record (email, amount, status) to credit and support your pass.</p>
<p>Our hosting provider necessarily processes standard server logs (IP address, browser type, pages requested, timestamps) to serve and secure the site. If you email hello@chinahaul.guide, we receive your email address and whatever you include, and use it only to reply and to keep a record of corrections or partnership discussions.</p>
<h2>Newsletter waitlist</h2>
<p>If you join The Haul Letter waitlist, we store your email address, the time you consented, and the page you signed up on, in our hosting database (Cloudflare KV). We use it only to send the newsletter — monthly, planned, not sending yet — and waitlist updates. We do not sell or share the list. Every issue will carry an unsubscribe link; you can also email hello@chinahaul.guide to unsubscribe or have your address deleted. A short-lived, hashed rate-limit counter (not your raw IP address) helps stop signup abuse and expires within an hour.</p>
<h2>Analytics and cookies</h2>
<p>We use Google Analytics 4 and Microsoft Clarity to understand which guides are useful and where pages are confusing. These services set cookies and process usage data such as pages viewed, approximate location, device and browser type, referring site, and — for Clarity — aggregated interaction data such as clicks, scrolling and heatmaps/session replays with sensitive fields masked. This data is processed by Google and Microsoft under their own privacy policies. We use it only in aggregate to improve the guides; we do not use it to identify individual readers. You can block or delete these cookies in your browser, or use Google's analytics opt-out tools, and the guides and tools will still work. Affiliate links are not live yet; when they are added they will be labelled where they appear.</p>
<h2>What we do not do</h2>
<p>We do not sell personal data. We do not run replica-goods marketplaces or agent funnels. We do not ask for passport numbers, payment cards or passwords by email — if anyone claiming to be us does, it is not us.</p>
<h2>Your choices</h2>
<p>You can ask what email correspondence we hold about you and ask us to delete it, via hello@chinahaul.guide. Browser tools can be used with cookies blocked; the guides and tools do not depend on tracking cookies.</p>
"""),

dict(slug="/refund-policy/", schema="WebPage",
 title="Refund Policy — ChinaHaul.guide",
 desc="Haul Pass refund policy: $14.99 for 45 days, 14-day refund while unused, no auto-renewal.",
 h1="Refund policy",
 sub="$14.99, 45 days, one payment — and a plain 14-day refund while unused.",
 crumb=[("Home","/"),("Refund policy","")],
 body="""
<p>The Haul Pass costs $14.99 as a single payment for 45 days of premium-pack access. It does not auto-renew, so there is no renewal charge to refund and nothing to cancel.</p>
<h2>14-day refund while unused</h2>
<p>If you buy a Haul Pass and do not open the premium pack, you can request a full refund within <strong>14 days of purchase</strong> by emailing hello@chinahaul.guide from your account email. Once the premium pack has been opened the pass counts as used and refunds are at our discretion, except where consumer law gives you a stronger right — in which case the law wins. Approved refunds go back through the original payment method via Waffo, and pass access ends when the refund is issued.</p>
<h2>Third-party purchases</h2>
<p>Goods you buy in China, and any future affiliate purchases (eSIMs, tickets, hotels), are contracts with those sellers. Their refund and return terms apply. A departure tax refund is a government-administered scheme, not a refund from us; our <a href="/policy/china-departure-tax-refund-explained/">explainer</a> describes how to claim it.</p>
<p>Questions: hello@chinahaul.guide.</p>
"""),
]
