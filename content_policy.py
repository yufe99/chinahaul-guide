# Policy / concept explainers.
def P(slug, title, desc, h1, sub, body, faq):
    return dict(slug=slug, title=title, desc=desc, h1=h1, sub=sub, body=body, faq=faq,
                crumb=[("Home","/"),("Policy guides","/policy/"),(h1,"")])

POLICY = [
dict(slug="/policy/", schema="CollectionPage",
 title="China Policy Guides: Visa-Free Entry, Tax Refunds, Payments Explained",
 desc="Plain-English explainers of the policies behind the China haul: visa-free entry, 240-hour transit, departure and instant tax refunds, Alipay, eSIMs and customs.",
 h1="Policy and concepts, explained",
 sub="The rules that make a China haul possible — dated, sourced, and written for shoppers, not lawyers.",
 crumb=[("Home","/"),("Policy guides","")],
 body="""
<p>Four policy shifts created the China haul: visa-free entry for 49 countries, 240-hour visa-free transit for 57, a departure tax refund that now starts at ¥200, and foreign-card payments inside Alipay and WeChat Pay. Each guide below states the rule, the date it was announced or changed, who it covers, and the traps. Official sources are linked; where a figure comes from reporting rather than a primary document, we say so.</p>
<div class="grid">
<div class="card"><h3><a href="/policy/china-visa-free-entry-explained/">Visa-free entry explained</a></h3><p>49 countries, 30 days, extended to 31 December 2028.</p></div>
<div class="card"><h3><a href="/policy/240-hour-transit-visa-explained/">240-hour transit explained</a></h3><p>57 countries, 65 ports, onward ticket to a third country.</p></div>
<div class="card"><h3><a href="/policy/china-departure-tax-refund-explained/">Departure tax refund explained</a></h3><p>About 9% back, from a ¥200 basket.</p></div>
<div class="card"><h3><a href="/policy/instant-tax-refund-explained/">Instant tax refund explained</a></h3><p>Get paid in the store, settle at departure.</p></div>
<div class="card"><h3><a href="/policy/alipay-wechat-pay-for-foreigners/">Alipay &amp; WeChat Pay for foreigners</a></h3><p>Link a foreign Visa or Mastercard before you fly.</p></div>
<div class="card"><h3><a href="/policy/esim-internet-in-china/">eSIM &amp; internet in China</a></h3><p>Connectivity, maps and apps that work on arrival.</p></div>
<div class="card"><h3><a href="/policy/customs-duty-bringing-goods-home/">Customs &amp; duty going home</a></h3><p>Allowances, declarations and keeping receipts.</p></div>
<div class="card"><h3><a href="/policy/what-you-cannot-bring-home/">What you cannot bring home</a></h3><p>Restricted goods and counterfeit risk.</p></div>
<div class="card"><h3><a href="/policy/vat-refund-vs-china-tax-refund/">VAT refund vs China tax refund</a></h3><p>Why China's scheme pays about 9%, not 20%.</p></div>
</div>
<p>Not sure which entry policy covers you? Use the <a href="/tools/china-visa-free-checker/">visa-free checker</a>, then confirm on an official consular page.</p>
""",
 faq=[("What changed to make the China haul practical?","30-day visa-free entry for 49 countries (extended to 31 December 2028), 240-hour visa-free transit for 57 countries, a departure tax refund from a ¥200 basket, and foreign-card payments in Alipay and WeChat Pay."),
      ("Are these guides official advice?","No. They are dated, sourced explainers for shoppers. Admission, refunds and customs decisions belong to the competent authorities — confirm on an official source before you travel or buy.")]),

P("/policy/china-visa-free-entry-explained/",
 "China Visa-Free Entry Explained: 49 Countries, 30 Days, to 2028",
 "China's unilateral visa-free entry covers ordinary passports from 49 countries for up to 30 days, extended 1 Dec 2026 until 31 Dec 2028. Who qualifies and the rules.",
 "China visa-free entry, explained",
 "49 countries, 30 days, no visa — the policy that put shopping trips on the map.",
 """
<p><strong>Short answer:</strong> if you hold an ordinary passport from one of 49 listed countries, you can enter mainland China without a visa for up to 30 days for tourism, business, visiting family or friends, exchanges or transit. On 1 December 2026, China's Ministry of Foreign Affairs extended the policy to 24:00 on 31 December 2028. The United Kingdom and Canada are on the list; the United States and India are not.</p>
<h2>Who is on the list</h2>
<p>Europe: France, Germany, Spain, Italy, Netherlands, Switzerland, Ireland, Hungary, Austria, Belgium, Luxembourg, Poland, Portugal, Greece, Cyprus, Slovenia, Slovakia, Norway, Finland, Denmark, Iceland, Monaco, Liechtenstein, Andorra, Bulgaria, Romania, Croatia, Montenegro, North Macedonia, Malta, Estonia, Latvia, Russia, Sweden and the United Kingdom. Asia-Pacific: Australia, New Zealand, Japan and South Korea. Americas: Brazil, Argentina, Chile, Peru, Uruguay and Canada. Middle East: Saudi Arabia, Oman, Kuwait and Bahrain. Brunei passport holders are covered under a separate arrangement with no announced end date, which is why some official FAQs say 50 countries.</p>
<h2>The rules that matter</h2>
<ul>
<li><strong>Ordinary passports only.</strong> Diplomatic and service passports follow other arrangements.</li>
<li><strong>30 calendar days</strong>, counted from the day after entry, per stay. The 2028 date is when the policy window ends, not a two-year stay.</li>
<li><strong>Listed purposes only:</strong> business, tourism, family or friend visits, exchanges, transit. Working or studying still needs the proper visa.</li>
<li><strong>Admission is decided at the border</strong>, and airlines check documents before boarding. Carry your onward or return booking and first hotel address.</li>
</ul>
<h2>Why shoppers care</h2>
<p>Visa-free entry removes the biggest friction from a short shopping trip: no consulate visit, no invitation letter, no fee. Combined with the ¥200 tax-refund minimum, a long weekend in Shanghai or Shenzhen can pay for part of itself if you were buying Chinese electronics or fashion anyway. Official statistics show the scale: 22.91 million foreign entries in the first half of 2026, 77.7% of them visa-free (National Immigration Administration figures reported in 2026).</p>
<h2>Sources and checking</h2>
<p>Primary announcements come from China's Ministry of Foreign Affairs, consular service and the National Immigration Administration. Start from an official consular notice such as the <a href="https://qa.china-embassy.gov.cn/eng/lsfw/202612/t20261207_12074180.htm" rel="noopener">embassy notice on extending the unilateral visa-exemption policy</a> and the <a href="https://us.china-embassy.gov.cn/eng/lsfw/zj/notice/202412/t20241224_11516392.htm" rel="noopener">visa-free entry FAQ</a>, then use our <a href="/tools/china-visa-free-checker/">checker</a> for a quick first pass. If your country is not listed, look at <a href="/policy/240-hour-transit-visa-explained/">240-hour transit</a> or apply for a tourist visa.</p>
""",
 [("Is the UK on China's visa-free list?","Yes. The United Kingdom was added in February 2026 and is among the 49 countries covered to 31 December 2028. Canada was added at the same time."),
  ("Can Americans enter China visa-free for 30 days?","No. The United States is not on the 30-day unilateral list. US passport holders can use 240-hour visa-free transit with an onward ticket to a third country or region, or apply for a visa."),
  ("How is the 30 days counted?","Up to 30 calendar days counted from the day after you enter, per the official FAQ. Do not plan to the last hour; leave a buffer.")]),

P("/policy/240-hour-transit-visa-explained/",
 "240-Hour Transit Visa Explained: 57 Countries, 65 Ports, Third-Country Rule",
 "China's 240-hour visa-free transit lets 57 nationalities stay 10 days with an onward ticket to a third country, entering through 65 designated ports.",
 "240-hour transit visa-free, explained",
 "Ten days in China without a visa — if your route, port and ticket all line up.",
 """
<p><strong>Short answer:</strong> nationals of 57 countries, including the United States, can transit mainland China visa-free for up to 240 hours (10 days) if they hold a confirmed onward ticket to a <em>different</em> third country or region, enter through one of 65 designated ports, and stay within the permitted areas of the 24 provinces in the scheme. The country list was last expanded on 20 August 2026, when Kyrgyzstan and Vietnam brought the total to 57.</p>
<h2>The four conditions, all at once</h2>
<ol>
<li><strong>Eligible passport.</strong> The 57 include the US, UK, Canada, most of Europe, Australia, New Zealand, Japan, South Korea, Singapore, Indonesia, Vietnam, Mexico, Brazil, Argentina, Chile, Qatar, the UAE and others.</li>
<li><strong>Third-country routing.</strong> Country A → mainland China → country/region B, where B differs from A. A round trip home and back does not qualify. Hong Kong, Macao and Taiwan are treated as separate regions in how the rule is commonly applied — verify your exact routing officially.</li>
<li><strong>Confirmed onward ticket</strong> with date and seat, departing within 240 hours.</li>
<li><strong>Designated port and permitted area.</strong> Entry through one of 65 ports (for example Shanghai Pudong and Hongqiao, Beijing Capital and Daxing, Guangzhou Baiyun, Shenzhen Bao'an), and travel only within the permitted areas attached to that entry.</li>
</ol>
<h2>How shoppers use it</h2>
<p>The classic haul routing is home → Shanghai or Shenzhen for several days of shopping → a third country such as Japan, South Korea or Thailand → home. Ten days is plenty for one or two cities, and the tax refund works the same as for any visitor: ¥200 minimum per store per day, about 9% net back on most goods, claimed when you leave the mainland. Keep refund goods unused and keep the paperwork in hand luggage.</p>
<h2>Traps</h2>
<ul>
<li>Booking a return to your origin as the "onward" leg — it fails the third-country test.</li>
<li>Entering at a non-designated airport, or planning side trips outside the permitted area.</li>
<li>Assuming the airline knows the rules. Print the official policy page and your onward ticket; check-in staff make the first decision.</li>
<li>Confusing this with the <a href="/policy/china-visa-free-entry-explained/">30-day visa-free list</a> — different countries, different logic.</li>
</ul>
<p>Check your passport in the <a href="/tools/china-visa-free-checker/">visa-free checker</a>, then confirm the current port list and permitted areas with the National Immigration Administration before booking.</p>
""",
 [("Does a Hong Kong stop count as the third country?","Hong Kong is treated as a separate region for transit purposes in common application of the policy, so routes like home → Shanghai → Hong Kong can qualify. Because routings are judged case by case, confirm yours with the airline and official sources."),
  ("Can I use 240-hour transit twice on one trip?","Each entry is assessed on its own routing and onward ticket. Do not assume back-to-back transits will be accepted; a visa is safer for complex itineraries."),
  ("Which ports can I enter through?","65 designated ports across 24 provinces, including the main Shanghai, Beijing, Guangzhou and Shenzhen airports. The permitted stay area depends on where you enter.")]),

P("/policy/china-departure-tax-refund-explained/",
 "China Departure Tax Refund Explained: ¥200 Minimum, About 9% Back",
 "How China's departure tax refund works: ¥200 same-store minimum, 11%/8% gross rates, about 9%/6% net, forms, customs check and airport claim steps.",
 "China departure tax refund, explained",
 "The 9% that makes the haul maths work — and the paperwork that decides whether you get it.",
 """
<p><strong>Short answer:</strong> foreign visitors who buy eligible goods at designated tax-refund stores, spend at least ¥200 in one store on one day, keep the goods unused and take them out of mainland China within 90 days can reclaim part of the VAT — 11% gross on most goods, about 9% net after the refund agency's roughly 2% fee. About 14,000 stores participated as of May 2026 reporting, and refund claimants rose 366% year on year in the first half of 2026 (State Taxation Administration figures reported in 2026).</p>
<h2>Eligibility in one list</h2>
<ul>
<li>You are a foreign visitor (or Hong Kong, Macao or Taiwan resident) who has been in mainland China no more than 183 consecutive days.</li>
<li>The store is a designated tax-refund store and issues the official refund application form — ask before you pay, not after.</li>
<li>One store, one day, at least ¥200. Baskets cannot be merged across stores or days. The minimum fell from ¥500 on 27 April 2025.</li>
<li>Goods leave with you, unused, within 90 days of purchase (28 days under instant refund).</li>
</ul>
<h2>The step-by-step claim</h2>
<ol>
<li><strong>In store:</strong> show your passport, confirm the store participates, and collect the refund application form plus invoice.</li>
<li><strong>Pack smart:</strong> keep refund goods accessible and unused; keep forms in hand luggage.</li>
<li><strong>At departure:</strong> customs verifies the goods and stamps the form — do this before checking bags if the goods are in checked luggage, following airport signage.</li>
<li><strong>Refund counter:</strong> present stamped form, passport and boarding pass. Cash up to ¥20,000; larger amounts by bank transfer.</li>
</ol>
<h2>Rates and the fee</h2>
<table><tr><th>Goods</th><th>VAT rate</th><th>Gross refund</th><th>Typical net after ~2% fee</th></tr>
<tr><td>Most consumer goods</td><td>13%</td><td>11%</td><td>About 9%</td></tr>
<tr><td>Some food, books, agricultural goods</td><td>9%</td><td>8%</td><td>About 6%</td></tr></table>
<p>The agency fee is set locally, so the net figure is an estimate. Run your basket through the <a href="/tools/china-tax-refund-calculator/">calculator</a>. Reporting in 2026 also described paperless/spot-check handling for claims under ¥10,000 from 1 July 2026 and cross-city claim-and-depart arrangements from September 2026 — useful, but airport practice varies, so arrive early.</p>
<p>Prefer money back in the store? Read <a href="/policy/instant-tax-refund-explained/">instant tax refund</a>. Wondering why Europe refunds more? See <a href="/policy/vat-refund-vs-china-tax-refund/">VAT refund vs China tax refund</a>.</p>
""",
 [("What is the minimum spend for the refund?","¥200 in the same store on the same day, since 27 April 2025."),
  ("Can I use the goods before leaving China?","No. Refund goods must be taken out unused; customs may inspect them at departure."),
  ("How much cash can I receive?","Cash refunds are capped at ¥20,000. Amounts above that are paid by bank transfer.")]),

P("/policy/instant-tax-refund-explained/",
 "Instant Tax Refund in China Explained: Get Paid in the Store",
 "Instant (buy-and-refund) tax refund pays you in store against a card pre-authorisation; you must still clear customs on departure within 28 days.",
 "Instant tax refund, explained",
 "Refund first, paperwork later — with a card hold that only releases when you actually leave.",
 """
<p><strong>Short answer:</strong> at participating stores, instant tax refund (often signed "buy and refund") pays your departure tax refund in the store, immediately, against a pre-authorisation hold on your bank card. When you depart, customs verifies the goods and the hold is released. If you do not complete the departure verification, the held amount can be charged back.</p>
<h2>How it differs from the airport claim</h2>
<table><tr><th></th><th>Standard refund</th><th>Instant refund</th></tr>
<tr><td>When you are paid</td><td>At the departure airport counter</td><td>In the store, at purchase</td></tr>
<tr><td>Card hold</td><td>None</td><td>Pre-authorisation for the refund amount</td></tr>
<tr><td>Departure deadline</td><td>Goods out within 90 days</td><td>Goods out within 28 days</td></tr>
<tr><td>Airport step</td><td>Customs stamp, then refund counter</td><td>Customs verification to release the hold</td></tr></table>
<p>The underlying eligibility is the same: designated store, ¥200 minimum in one store on one day, passport shown at purchase, goods unused. The refund maths is also the same — about 9% net on most goods after the roughly 2% agency fee; estimate yours with the <a href="/tools/china-tax-refund-calculator/">calculator</a>.</p>
<h2>Who should use it</h2>
<p>Instant refund suits shoppers who want the cash flow during the trip and are certain of their departure date and airport. It is riskier if your plans may change, if your card has low limits (the hold reduces available credit), or if you might depart from a port where verification is unclear. Growth has been rapid: reporting after the April 2025 revamp described instant-refund transactions multiplying many times over within a month, from a small base.</p>
<h2>Do not skip the airport step</h2>
<p>The single expensive mistake is treating instant refund as finished business. Keep the form, keep the goods unused and accessible, and complete customs verification on departure so the pre-authorisation is released. Full background: <a href="/policy/china-departure-tax-refund-explained/">departure tax refund explained</a>.</p>
""",
 [("Is instant refund available in every refund store?","No. It is offered by a subset of designated stores, concentrated in major shopping cities. Ask before paying."),
  ("What happens if I miss the 28-day deadline?","The card pre-authorisation can be converted into a charge for the refund amount. Only choose instant refund with a firm departure plan."),
  ("Does instant refund pay a higher rate?","No. The rates and agency fee are the same; only the timing and the card hold differ.")]),

P("/policy/alipay-wechat-pay-for-foreigners/",
 "Alipay & WeChat Pay for Foreigners: Link a Foreign Card Before You Fly",
 "Foreign visitors can link Visa and Mastercard to Alipay and WeChat Pay. Setup steps, limits, fees and what still needs cash or a physical card.",
 "Alipay and WeChat Pay for foreigners",
 "China runs on QR codes. Set up before departure and the haul gets much easier.",
 """
<p><strong>Short answer:</strong> download Alipay (and ideally WeChat) before you fly, register with your home mobile number, verify your identity with your passport in the app, and link a foreign Visa or Mastercard. In China you then pay by scanning the merchant's QR code or showing yours. Official-adjacent reporting put international-visitor mobile payments above 5 million users and 90 million transactions in the first half of 2026 — this is now the normal way visitors pay.</p>
<h2>Setup checklist</h2>
<ol>
<li>Install Alipay and WeChat from your home app store; register with your usual phone number.</li>
<li>Complete identity verification with your passport exactly as printed.</li>
<li>Link a Visa or Mastercard (credit or debit). Tell your bank you are travelling so fraud filters do not block the first payments.</li>
<li>On arrival, make one small test payment — a metro ride or convenience store — before a big electronics purchase.</li>
<li>Keep a physical card and some cash as backup for hotels, deposits and the occasional terminal that prefers cards.</li>
</ol>
<h2>Limits, fees and friction</h2>
<p>Per-transaction and annual limits apply to foreign-card payments inside the apps, and they change; large purchases may need to be split or paid by physical card at the till. Card networks and issuers may add foreign-transaction fees, and the apps may charge a service fee above certain transaction sizes — check the confirmation screen before you approve, because the amount shown there is the amount that matters. Refunds go back to the original card and can take days.</p>
<p>Some functions remain mainland-account territory: person-to-person transfers, certain mini-programs and local services may not work fully with a foreign card. For shopping, transport and restaurants, foreign-card QR payment covers the great majority of situations a visitor meets.</p>
<h2>Shopping-specific tips</h2>
<ul>
<li>For tax-refund purchases, pay however you like — eligibility depends on the store and the form, not the payment method. Instant refund additionally needs a card for the pre-authorisation hold.</li>
<li>Keep payment screenshots with invoices; they help if a store must reissue paperwork.</li>
<li>Never pay a "personal shopper" by QR transfer to a personal account without a contract and receipts; see <a href="/blog/personal-shopper-cost-china-by-city/">personal shopper costs</a>.</li>
</ul>
<p>Connectivity first: <a href="/policy/esim-internet-in-china/">eSIM and internet in China</a>.</p>
""",
 [("Can I use Alipay in China with a foreign card?","Yes. Foreign visitors can link Visa and Mastercard after passport verification in the app, then pay by QR code at most merchants."),
  ("Do I still need cash in China?","A small amount is wise for backup, but QR payment plus a physical card covers nearly everything a visitor buys."),
  ("Are there fees for foreign-card QR payments?","Possibly, from your card issuer and, above certain sizes, the app. The confirmation screen shows the total before you approve.")]),

P("/policy/esim-internet-in-china/",
 "eSIM & Internet in China for Visitors: What Works on Arrival",
 "How foreign visitors get online in China: travel eSIMs, roaming, hotel Wi-Fi, and which apps and maps to prepare before departure.",
 "eSIM and internet in China",
 "Land connected, pay by QR, navigate without drama — preparation beats improvisation.",
 """
<p><strong>Short answer:</strong> most haul visitors use either a travel eSIM bought before departure or their home carrier's roaming. Both keep your usual apps working more smoothly than local Wi-Fi alone. Install and test whatever you choose before you fly, download offline maps and translation packs, and make sure Alipay or WeChat Pay is already verified — payment setup is miserable on airport Wi-Fi with a queue behind you.</p>
<h2>Your options</h2>
<table><tr><th>Option</th><th>Strengths</th><th>Watch out for</th></tr>
<tr><td>Travel eSIM</td><td>Activate on landing; predictable price; keeps home number for codes</td><td>Phone must support eSIM and be unlocked; data-only plans have no local number</td></tr>
<tr><td>Home-carrier roaming</td><td>Zero setup; calls and SMS just work</td><td>Daily fees add up; check the China rate before departure</td></tr>
<tr><td>Hotel/café Wi-Fi</td><td>Free</td><td>Login pages, variable speed, not available while shopping</td></tr>
<tr><td>Local SIM</td><td>Local number for deliveries and mini-programs</td><td>Passport registration in store; time cost on a short trip</td></tr></table>
<p>We do not quote specific eSIM plan prices here: trackers disagreed with each other even in December 2026 and prices move weekly. Compare the data allowance against your trip length — maps, translation and payment apps are light; uploading haul videos is not.</p>
<h2>Apps to prepare</h2>
<ul>
<li><strong>Payments:</strong> Alipay and/or WeChat, verified and card-linked (<a href="/policy/alipay-wechat-pay-for-foreigners/">setup guide</a>).</li>
<li><strong>Maps:</strong> a China-capable map app with offline city packs; save hotel and target malls as pins with Chinese names for taxi drivers.</li>
<li><strong>Translation:</strong> camera translation for labels, sizes and refund-store signage.</li>
<li><strong>Transport:</strong> metro and ride-hailing mini-programs inside Alipay/WeChat where available to foreign cards.</li>
</ul>
<h2>Honest limits</h2>
<p>Internet access in mainland China is regulated, and some foreign services are unavailable or unreliable without arrangements made before arrival. We do not provide circumvention instructions. Plan so that nothing essential — payments, hotel address, onward ticket, refund forms — depends on a single app or connection.</p>
""",
 [("Should I buy an eSIM before flying to China?","For most short shopping trips, yes: install it at home, activate on landing, and keep your home number for verification codes. Check your phone supports eSIM and is unlocked."),
  ("Will Alipay work on hotel Wi-Fi?","Usually, but do not rely on it for setup. Verify your account and link your card before departure, then test with a small payment."),
  ("How much data do I need?","Maps, payments and translation are light users. Video uploads dominate; offload those to hotel Wi-Fi or buy a larger allowance.")]),

P("/policy/customs-duty-bringing-goods-home/",
 "Customs & Duty When Bringing a China Haul Home",
 "Duty-free allowances, declarations and receipts: how to bring Chinese shopping home without customs surprises, in general terms for major regions.",
 "Customs and duty bringing goods home",
 "The refund at departure is only half the story. Your home customs allowance is the other half.",
 """
<p><strong>Short answer:</strong> almost every country gives returning travellers a duty-free allowance for goods bought abroad, and taxes goods above it. The allowance, the rates and the declaration process are set by your home country, not by China, and they differ enough that no single number belongs in a headline. The universal rules: keep receipts, know your allowance before you shop, declare honestly, and never split purchases across companions to dodge duty.</p>
<h2>How allowances generally work</h2>
<ul>
<li><strong>Personal allowance:</strong> a value threshold below which no duty or import tax is charged on goods for personal use. Alcohol and tobacco usually have separate, stricter limits.</li>
<li><strong>Above the allowance:</strong> duty and/or VAT/GST may apply to the excess or, in some systems, to the full value of an item that cannot be split. High-value electronics are the classic haul item that crosses thresholds.</li>
<li><strong>Commercial quantities</strong> — multiples of the same item, goods for resale — can be treated as imports, not personal shopping, with different rules.</li>
</ul>
<h2>Receipts are your friend</h2>
<p>Keep invoices and tax-refund forms for everything significant. They prove what you paid (customs may otherwise value goods at local retail), they support warranty claims, and they document that goods are genuine retail purchases. Photograph receipts as backup; thermal paper fades.</p>
<h2>Worked thinking, not a quote</h2>
<p>Suppose your home allowance were the equivalent of ¥5,000 and you brought home ¥8,000 of electronics and fashion. The ¥3,000 excess is what your home system taxes, at its rates — which can easily exceed the roughly 9% China refund you claimed on departure. The haul still wins when the China price gap is large (documented examples include DJI cameras about 24% cheaper before refund), but the margin must survive both ends of the journey. Check your own allowance on your customs authority's website before the trip, not in the arrivals hall.</p>
<p>Related: <a href="/policy/what-you-cannot-bring-home/">what you cannot bring home</a> and <a href="/blog/bringing-chinese-goods-home-customs/">our customs walkthrough</a>.</p>
""",
 [("Do I pay duty on everything I buy in China?","Only above your home country's duty-free allowance, at your home rates. Check the allowance and declaration rules with your own customs authority before travelling."),
  ("Should I declare goods above the allowance?","Yes. Declaring is usually a form and a payment; not declaring risks seizure, fines and a record. Keep receipts to prove values."),
  ("Can I bring goods for resale in my suitcase?","Commercial quantities can be treated as imports rather than personal effects. If you are reselling, use proper import channels and advice.")]),

P("/policy/what-you-cannot-bring-home/",
 "What You Cannot Bring Home From China: Restricted Goods & Counterfeit Risk",
 "Counterfeits, restricted foods, medicines, wildlife products and batteries: the haul items that get seized, fined or refused at home.",
 "What you cannot bring home",
 "The cheapest item in the market can become the most expensive one at customs.",
 """
<p><strong>Short answer:</strong> counterfeit goods, many fresh foods and meats, certain medicines, wildlife products and loose lithium batteries are the categories most likely to be seized or cause trouble when a China haul comes home. Rules are set by your destination country and by airlines, and they are enforced regardless of how openly an item was sold in China.</p>
<h2>Counterfeits and replica goods</h2>
<p>Replica sneakers, bags and watches are the grey economy sitting next to the legitimate haul. Bringing counterfeits home risks seizure and fines in many jurisdictions, and shipping them risks more. This site does not link to replica spreadsheets, agents or sellers. The legitimate version of the same trip — Chinese brands bought in their own stores, with invoices and tax-refund forms — is where the documented savings are anyway.</p>
<h2>Food, medicine and natural products</h2>
<ul>
<li><strong>Fresh meat, fruit and plants</strong> are restricted or banned by many countries for biosecurity; sealed, shelf-stable snacks are usually safer but still check.</li>
<li><strong>Herbal and traditional medicines</strong> may contain ingredients controlled at home. Keep original sealed packaging and ingredient lists; when in doubt, do not pack it.</li>
<li><strong>Wildlife products</strong> — ivory, certain skins, coral, some traditional-medicine ingredients — can carry severe penalties under CITES and national law.</li>
<li><strong>Prescription medicines</strong> for personal use generally need original packaging and, ideally, the prescription.</li>
</ul>
<h2>Batteries and electronics</h2>
<p>Power banks and spare lithium batteries belong in hand luggage under airline rules, with capacity markings visible; damaged or unmarked batteries can be refused. Drones add a second layer: registration and flight rules at home, plus export and airline carriage rules. Check both before buying, not at the gate.</p>
<h2>The simple filter</h2>
<p>Before buying anything unusual, ask three questions: Is it genuine retail with an invoice? Is it legal to import where I live? Can the airline carry it? If any answer is unclear, leave it in China. See also <a href="/policy/customs-duty-bringing-goods-home/">customs and duty</a>.</p>
""",
 [("Can I bring replica goods home in my suitcase?","It risks seizure and fines in many countries, and we do not help source them. Buy genuine Chinese brands instead — that is where the documented price gaps are."),
  ("Can I bring Chinese snacks and tea home?","Sealed, shelf-stable items are commonly allowed, but fresh meat, fruit and plants are widely restricted. Check your home biosecurity rules for the specific item."),
  ("Where do power banks go in luggage?","Hand luggage, under airline lithium-battery rules, with capacity markings visible. Unmarked or damaged batteries can be refused.")]),

P("/policy/vat-refund-vs-china-tax-refund/",
 "VAT Refund vs China Tax Refund: Why China Pays About 9%",
 "Europe's VAT refunds vs China's departure tax refund compared: rates, operator fees, minimums and why the net percentages differ.",
 "VAT refund vs China tax refund",
 "Same idea, different arithmetic. China's refund is smaller, simpler and starts at ¥200.",
 """
<p><strong>Short answer:</strong> both schemes return part of the consumption tax in the price when a visitor exports the goods. Europe's VAT rates are higher, so gross refunds look bigger — but private operators there commonly keep a large slice, often estimated at 30–40% of the gross VAT. China's gross rates are 11% or 8%, the agency fee is only about 2% of the invoice, and the net lands near 9% or 6% with a low ¥200 minimum.</p>
<table><tr><th></th><th>China departure refund</th><th>Typical European VAT refund</th></tr>
<tr><td>Tax in price</td><td>13% or 9% VAT</td><td>Often 19–25% VAT</td></tr>
<tr><td>Gross refund rate</td><td>11% or 8%</td><td>Varies by country and operator</td></tr>
<tr><td>Operator/agency take</td><td>About 2% of invoice</td><td>Commonly a large share of gross VAT (estimates 30–40%)</td></tr>
<tr><td>Typical net to shopper</td><td>About 9% or 6%</td><td>Often roughly half to two-thirds of the VAT</td></tr>
<tr><td>Minimum spend</td><td>¥200, same store, same day</td><td>Varies; often higher thresholds</td></tr>
<tr><td>Instant option</td><td>Yes, at participating stores, card hold</td><td>Offered by some operators</td></tr></table>
<h2>Why the comparison matters for a haul</h2>
<p>Shoppers arriving from Europe sometimes expect a 15–20% refund and budget accordingly. In China the refund is a useful top-up on a price gap that already exists — a camera 24% cheaper before refund, for example — not the main event. Conversely, the low ¥200 minimum and small agency fee mean ordinary baskets qualify and keep most of the gross refund, which suits a suitcase of mid-priced Chinese brands better than a single luxury purchase.</p>
<h2>What is the same everywhere</h2>
<ul>
<li>Goods must leave unused, with forms verified by customs at departure.</li>
<li>The store must participate and issue the right paperwork at purchase.</li>
<li>Your home customs allowance still applies on arrival; a departure refund does not exempt you from import duty at home.</li>
</ul>
<p>Estimate your refund with the <a href="/tools/china-tax-refund-calculator/">calculator</a> and read the <a href="/policy/china-departure-tax-refund-explained/">full explainer</a>.</p>
""",
 [("Why is China's refund only about 9%?","The gross rate is 11% on 13%-VAT goods, and the agency fee of about 2% of the invoice leaves roughly 9% net. The tax itself is lower than in much of Europe."),
  ("Is China's refund better or worse than Europe's?","Smaller percentage, lower minimum, smaller operator cut. It suits mid-priced baskets of Chinese brands rather than single luxury items."),
  ("Does claiming a refund affect duty at home?","No. Home customs allowances and duty apply independently when you arrive.")]),
]
