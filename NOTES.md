# Notes

Freshers were missing from the feed because "0-2 yrs" was being read as 2 years instead of 0. I changed it to use the lowest number.
City names only matched if the capitals were the same, so "Bangalore" never became Bengaluru. The lookup ignores case now.
Duplicates got through when the case differed or the link had a tracking tag on the end. Dedupe now compares cleaned-up company, title and city, and the link without the tag.
The tests couldn't even start at first because pytest couldn't find the jobfeed package. An empty conftest.py fixed that.
I added search() and a small server for GET /jobs?city=Pune&q=analyst, which returns the newest jobs first.
I didn't use Flask or a database. For one endpoint and 325 jobs, plain Python was enough.