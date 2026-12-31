# face.json rules

Never put face.json, pictures or the key in this repository: it is public.

Example (made-up data):

    {"date":"2030-01-02",
     "today":{"icon":"sun","hi":44,"lo":31,"later":{"5 PM":["moon",40],"10 PM":["moon",34]}},
     "todos":["Milk","Call Sam"],
     "plan":{"1/2":["7:30","Townville","4"],"1/4":["2:00","Tires","",["5:00 Haircut"]]},
     "more":["Milk","Call Sam","Library"],
     "details":[["Wed 1/2","Townville",["Main Gym, 1 Main St","7:30 First of 4 games"]]]}

- date: today in New York.
- icon: sun, moon, partly, cloud (fog too), rain, snow (sleet too) or storm.
- later: rain, snow or storm if the hourly table shows it for that hour with a chance of 40% or more. Otherwise by sky cover: up to 40% moon after sunset or sun before it (in winter 5 PM is after sunset), up to 75% partly, above that cloud. Leave out an hour that has passed or can't be found. Never guess.
- todos: in his order, at most 13 characters each. The base screen shows the first 8, fewer on a busy two weeks.
- more: the same list, longer, up to 20.
- plan: each day from today through 14 days ahead with confirmed games, a shift or a timed appointment, by month/day without leading zeros. First the main thing: the games (the first place, if two), otherwise the earliest timed thing. Start time without AM or PM; town or thing in at most 10 characters; number of games there, digits only ("" if not a game or not known; count them in the event's description). Then, only if there is more that day, a list of EVERY other thing, timed first, then all-day items and deadlines, at most 16 characters each, with the start time if there is one. Include events he added himself. Leave out cancelled and optional events, and free ones that are not a deadline or a dated thing he is watching. A day with only an all-day item is not in plan. A day not in plan is drawn as Available, so check that none is missing.
- details: the days of plan in date order, plus days with only an all-day item. [weekday and date, town or thing, lines]. First line: place and street address, at most 34 characters, no zip code. Then one line per game or timed item starting with its time ("6:30 Girls 6th: Oakdale", with the opponent), at most 34 characters, then all-day items.
- Never an amount of money, a password or an account number anywhere.

Build: `bash maker/make.sh <folder with face.json> <key>`. It must print "tap.bin OK" and end with "READY".
"TOO MANY EXTRAS": keep only the first extra of each day; if needed drop those of the last days. "TOO LONG": shorten those texts.
Look at watch-face.png once: no text may be cut off or touch other text. Commit only tap.bin.

To build and upload in one go: `bash maker/post.sh <folder with face.json> <key>`. It must end with "POSTED". It uploads to the branch claude/face; the sending page takes the newest face of main and claude/face.
