# Notes

The fresher feed was dropping people because ranges like "0-2 yrs" were judged on the top number (2) instead of the bottom one (0). Now it takes the lowest number.
"Bangalore" and "PUNE" weren't being cleaned up because the city lookup cared about capital letters. It ignores case now.
The same job showed up twice when the title was in different case or the link had "?utm_source" on the end. Dedupe now compares company, title and city without caring about case, and ignores the tracking part of the link.
pytest couldn't import the jobfeed package to begin with, so I added an empty conftest.py.
I added search() and a small server in backend/ for GET /jobs?city=Pune&q=analyst. It returns JSON, newest jobs first.
I skipped Flask, a database and fuzzy matching. One endpoint over 325 jobs didn't need any of them, so it's plain Python with nothing to install.
Live: https://<your-app>.onrender.com/jobs?city=Pune&q=analyst