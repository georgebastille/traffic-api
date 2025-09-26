# Traffic History Dashboard
End Goals
Allow a user to enter a start and end point, and a time of arrival to monitor, defined as a Route.
Allow a user to view the history (max 30 days) of each Route as a time series chart, as well as a large display showing the best time to leave right now.
Allow an admin to update/add/delete any route.

System Proposal
Vercel Hosted App
Dashboard and backend in Next.js
PostgresDB (production), sqlite3 (local for development)
Google API for retrieveing traffic data.

Code specifics
Clean API design:
All DB code should be encapsulated in classes (one for postgres, one for sqlite) with an access API that is independent of DB choice. It is important that switching between DBs is simple.
The DB managing classes should construct the DB on init if it does not exist, such that the first run off the app will create everything needed. FOr local dev, it should also add some sample data to support testing.
THe traffic calls should be excapsulated in a class with a clean API such that the traffic engine could be changed. 
The app has two parts, which should be completely separate and communicate only via DB calls.
One part is the traffic lookup system. It will function as follows:
- vercel cron job will trigger every 5 mins and call a handler
- handler will pull current Route configs from the DB and identify any that are active at this time (time zones management important here)
- handler will run active Route lookups and write results to the DB 
- data older than 30 days will be removed from the DB

Optimisations:
When a config is created, a route api call should be done to identify the lat long of the start and endpoints (save them) and the traffic free time. This will then inform the times at which the Route should be checked, lets start with 2x the traffic free time to the traffic free time. 

Second part is the UI:
Client lands on the home pages which contains a description of the app and a side panel with links to each Route. Tapping on a route will show the plot of the best departure time over the last 30 days, coloucoded by if the route is the same as the traffic free route or different.


Process:
Step 1: Analyse existing code.
Step 2: Produce detailed design docs.
Step 3. Break into milestones that can be tested separtly.
Step 4. Restructure codebase to fit a next.js vercel project 
Step 5. Milestone 1: a basic vercel app that has a cron job that simply calls a function that prints a message to the logs. We will deploy and verify this is working before moving on.
Step 6. ...figure out milestones.
