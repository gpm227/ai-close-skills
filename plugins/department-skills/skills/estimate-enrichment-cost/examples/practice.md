# Price an enrichment run before you spend

## Sample input

The balance is 90 credits. Of 20 rows, two repeat existing keys and three more already have usable results. The provider bills two credits per email request and four per mobile request. Fifteen need email and only five of those also need mobile. The cap is 45.

## Expected handoff

Email costs 30 credits and mobile costs 20. The full request costs 50 and exceeds the cap by five. Email-only costs 30 and would leave 60. Under email-first priority three additional mobiles fit the cap, bringing the total to 42. A balance-only request returns 90 without a paid lookup.
