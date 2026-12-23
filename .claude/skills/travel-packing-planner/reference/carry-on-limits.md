# Carry-on baggage limits, by carrier type

These are typical ranges, not a live lookup. Airlines revise weight and size limits by
fare class and route, and enforcement varies. Treat every figure here as directional and
tell the user to confirm the exact number for their booking before packing to the edge
of it.

**Checked on 2026-07-27** against airline policy pages and current baggage-rules
coverage (sources at the end of this file). Airline policies and security rules change
without notice -- always add a line to the output telling the traveler to verify the
exact figure with their carrier and the relevant security authority before departure.

## Contents

- US and North American carriers
- European legacy carriers
- European and Asian budget carriers
- Long-haul international economy
- Liquids rules (TSA and EU)
- How to use this file

## US and North American carriers

Delta, American, United and Alaska publish the same **size** limit for the cabin bag,
22 x 14 x 9 in (56 x 36 x 23 cm) including wheels and handles. Southwest's cabin bag is
larger, 24 x 16 x 10 in -- do not assume it matches the other four. None of these five
carriers publishes or routinely enforces a **weight** limit on domestic routes. A bag is
checked at the gate almost always because it looks oversized, rarely because it is
weighed. On international routes operated by the same carriers, a weight limit sometimes
applies -- check the specific route.

Working assumption when nothing else is known and the traveler is flying a US domestic
carrier: no meaningful weight ceiling, so size and personal ability to lift the bag
overhead are the real constraints, not the gram count in step 7. If the carrier is
Southwest specifically, use its larger 24 x 16 x 10 in size ceiling, not the 22 x 14 x 9
figure.

## European legacy carriers

Full-service European carriers (British Airways, Air France, KLM, Lufthansa, TAP,
Iberia) typically allow one cabin bag in the 10-12 kg range plus one small personal
item, with size limits close to 55 x 40 x 20-25 cm. Whether the weight limit varies by
fare class differs by carrier -- do not assume every basic/light fare is capped lower
than the standard allowance. TAP Air Portugal, specifically, publishes one flat cabin
bag allowance (10 kg, 55 x 40 x 25 cm) that does **not** change by fare class (Basic,
Classic, Plus): treat "TAP basic fare" and "TAP" as the same 10 kg limit rather than
assuming a discounted-fare figure. Other carriers in this group have not been checked
individually here -- confirm per carrier before quoting a fare-specific number.

Working assumption for an unspecified European legacy carrier: **10 kg** cabin bag
budget. Do not assert a lower "basic fare" figure for a named carrier unless it has been
confirmed for that specific carrier.

## European and Asian budget carriers

These enforce weight and size at the gate more often than any other group, and
gate-check fees for an oversized or non-compliant bag are meaningful.

- The free "small personal item" bag (fits under the seat) varies far more between
  budget carriers than the legacy group above: Ryanair's is roughly 40 x 30 x 20 cm with
  **no published weight limit**, while easyJet's is roughly 45 x 36 x 20 cm capped at
  15 kg. Do not quote a single weight figure for "the budget-carrier personal item" --
  say it ranges from unlimited to about 15 kg depending on carrier, and confirm the
  named carrier's own page.
- A paid "priority" or larger "cabin bag" fare tier typically allows a bigger bag,
  roughly 55 x 40 x 20-25 cm, at a weight around 10-15 kg depending on carrier (for
  example Ryanair's priority bag is 10 kg, easyJet's Hands Free/FLEXI large cabin bag is
  up to 15 kg).

Working assumption for an unspecified European or Asian budget carrier with no fare
tier stated: **8 kg**, as a conservative placeholder for the free/basic tier -- but flag
this explicitly as a placeholder, since actual free-tier weight limits for this group
range from no stated limit to 15 kg, not a tight band around 8 kg.

## Long-haul international economy

Long-haul economy on full-service international carriers (Emirates, Singapore
Airlines, Qantas, ANA, and similar) commonly allows a cabin bag around 7-10 kg plus a
laptop bag or handbag as a second item, with size near 55 x 38 x 20 cm. Business and
first class allowances are typically higher and sometimes allow two full bags.

## Liquids rules (TSA and EU) -- checked 2026-07-27

**US (TSA):** the 3-1-1 rule is still the standard nationwide as of this check: each
liquid, gel or aerosol container **3.4 oz (100 ml) or less**, all containers fitting
inside **one quart-sized, clear, resealable bag**, one such bag per passenger. TSA is
rolling out CT scanners that can screen liquids without removing the bag from the
carry-on at some checkpoints, but this does not raise the 100 ml per-container limit --
it only means the bag may not need to come out at those specific lanes. Do not tell a
traveler they can carry larger containers based on CT scanner rollout; the 3-1-1
container limit is unchanged nationwide.

**EU/UK:** this is a genuine patchwork right now, not a settled rule change. Some EU
airports have new CT-based scanners (branded C3 / EDSCB) certified to let liquids in
containers up to roughly 2 liters go through without the separate bag; most EU and UK
airports still enforce the older 100 ml-per-container rule in a single transparent
resealable bag (historically capped near 1 liter total across containers). Airports have
also had certified equipment temporarily reverted to the 100 ml rule over recertification
issues, and an airport having the new scanners on departure does not guarantee the
return airport does. **Default to the standard 100 ml rule for any EU/UK airport not
confirmed otherwise**, since packing to the larger allowance and hitting an unequipped
checkpoint means the item gets confiscated.

Point the traveler at the TSA site (tsa.gov) or their departure airport's own security
page for the current rule at their specific airport rather than treating this file as
the live authority -- both regimes are actively changing.

## How to use this file

In step 7 of `SKILL.md`, pick the working assumption matching the stated or inferred
carrier type, or use the traveler's stated exact limit if they gave one. Never invent a
fare-specific number for a named carrier that has not been checked (see the TAP note
above for what happens when that assumption is wrong). Always add a line to the output's
`ASSUMPTIONS` block naming which figure was used, that it was checked 2026-07-27, and
that it should be reconfirmed with the carrier and the relevant security authority
before departure, since none of the numbers above are guaranteed for any specific
flight or checkpoint.

## Sources (checked 2026-07-27)

- TSA 3-1-1 rule current status: https://www.visaverge.com/travel/tsa-liquid-rules-update-what-travelers-need-to-know-before-their-next-flight/
- EU/UK liquids rule patchwork and C3/EDSCB scanner rollout: https://simpleflying.com/eu-airports-ditch-100ml-hand-baggage-restrictions/
- US carrier (Delta/American/United/Alaska) cabin bag size: https://www.smartertravel.com/the-real-rules-for-carry-on-luggage/
- Southwest cabin bag size (24 x 16 x 10 in): https://www.kayak.com/news/?p=37392
- TAP Air Portugal hand baggage allowance (flat across fares): https://www.flytap.com/en-us/information/baggage/hand-baggage
- Ryanair and easyJet personal item and cabin bag figures: https://wow-travel.co.uk/blogs/news/ryanair-vs-easyjet-cabin-bag-allowance-the-complete-guide-2026
