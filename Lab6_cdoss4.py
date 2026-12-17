"""
Hacker News Top Submissions Refactor
Christian Doss
Gets top stories from Hacker News API and handles articles missing comment counts and plots them on a chart as well
Starter code based on hn_submissions.py from Python Crash Course chapter 17
12/18/2026
"""

from operator import itemgetter
import plotly.express as px
import requests

# Make an API call and check the response.
url = "https://hacker-news.firebaseio.com/v0/topstories.json"
r = requests.get(url)
print(f"Status code: {r.status_code}")

# Process information about each submission.
submission_ids = r.json()
submission_dicts = []
for submission_id in submission_ids[:30]:
    # Make a new API call for each submission.
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    print(f"id: {submission_id}\tstatus: {r.status_code}")
    response_dict = r.json()

    # Build a dictionary for each article.
    submission_dict = {
        'title': response_dict['title'],
        'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
        'comments': response_dict.get('descendants', 0),
    }
    submission_dicts.append(submission_dict)

submission_dicts = sorted(submission_dicts, key=itemgetter('comments'), reverse=True)

for submission_dict in submission_dicts:
    print(f"\nTitle: {submission_dict['title']}")
    print(f"Discussion link: {submission_dict['hn_link']}")
    print(f"Comments: {submission_dict['comments']}")

links = []
comment_counts = []
article_titles = []

for submission_dict in submission_dicts:
    title = submission_dict['title']
    hn_link = submission_dict['hn_link']
    article_link = f"<a href = '{hn_link}'>{title}</a>"

    links.append(article_link)
    comment_counts.append(submission_dict['comments'])
    article_titles.append(title)

chart_title = "Most Commented Articles on Hacker News"
labels = {'x': 'Article', 'y': 'Comments'}
fig = px.bar(
    x = links,
    y = comment_counts,
    title = chart_title,
    labels = labels,
    hover_name = article_titles,
)
fig.update_layout(
    title_font_size = 28,
    xaxis_title_font_size = 20,
    yaxis_title_font_size = 20,
)
fig.update_traces(marker_color = 'Red', marker_opacity = 0.5)
fig.show()