0:00All right. Hello everyone. I am super excited to do this session today. Uh we're going to go from assuming you have
0:088 secondsnever used cursor before or you've never used it for product management work.
0:1111 secondsToday we're going to go through an entire endtoend workflow from how you can take information you have a bunch of user survey data. We're going to get
0:1919 secondsideas from that and we're going to go we're going to show you bunch of different things you can use translate that into different templates use it to write a prd and ultimately we're going to actually of course because we're in
0:2828 secondscursor we're going to build a uh a live working prototype. So the way that the format of this workshop will uh will
0:3535 secondswork is that there are real files for you to download. So right now I am on uh this is my website. So fullstackpm.com uhcursorworkshop.
0:4444 secondsUm if someone maybe could paste that in the chat that'd be good. Um and so if you go to this website then you can download the files. Every single thing
0:5252 secondsthat I am doing here today uh will be is with these exact files and then as we go uh we'll have the exact prompts that you
1:001 minutecan put in um for yourself. So we'll have the the real prompts that I am putting in. I'm going to use these exact same ones. You can put them into your
1:071 minute, 7 secondscursor and it will do you know the same things in in as much as LLM's uh do the same things. Uh so it should be basically the same. So, I would say if
1:161 minute, 16 secondsyou want to follow along and you want to do everything as I do it, I'll go slow enough for that to happen. If you fall behind or uh you don't have cursor
1:241 minute, 24 secondsinstalled or you're hitting any technical difficulties, you can definitely watch. I'm going to narrate the whole time as we go. So, I'll kind of point out what's happening on the screen and and I'll talk through it. Um
1:331 minute, 33 secondsand then the you can always go back to this website, download it, do all of this on your own later. So, this will be up and totally available for you to to
1:411 minute, 41 secondsdo. So, that's the format. Uh there aren't really slides. Uh, I've put on on LinkedIn and Twitter that there this would be 100% interactive, zero slides,
1:481 minute, 48 secondswhich a lot of people liked. Um, and this is what I'll use to kind of guide us through as we go.
1:531 minute, 53 secondsAwesome. Maybe you want to start off by introducing yourself.
1:551 minute, 55 secondsYeah. So, uh, so I'm Carl. I've been a product manager for eight years. I was at some startups and then I was at Good
2:022 minutes, 2 secondsRX and then Redfin. And about a year ago when the vibe coding first became a term, Andre Kaparthy tweeted about it
2:112 minutes, 11 secondsand then it just really took the world by storm. I remember seeing the that vibe coding was was a thing. And uh I still thought that it was still a little
2:202 minutes, 20 secondsbit probably like still kind of an engineering thing that only engineers did, not really product managers. And then I came across this nice little
2:272 minutes, 27 secondsguide and it was the 15 rules of vibe coding. And this is what really got me started. It's a little bit outdated now,
2:332 minutes, 33 secondsbut it's honestly still pretty good. And of course, what the the first tool that this recommends is using cursor. And uh I was just super excited to actually be
2:422 minutes, 42 secondslike, okay, is it possible to just open cursor and just build something? And I prompted something and I made a little website. And there's been some stuff that I' had been wanting to build for a
2:512 minutes, 51 secondswhile. Um I have the biggest product management meme page in the world. And I had been thinking, okay, is can I use AI to help me make these memes or at least
3:003 minutesmake some of the parts like sourcing the memes and stuff like that, make it a little bit easier. And so I had had this idea baking in my head for a while of something that I wanted to build. And
3:073 minutes, 7 secondsnow I just I just loaded up cursor and I uh I just prompted and I had an idea of like how I could match the memes to
3:143 minutes, 14 secondsdifferent concepts. I would say uh so I did end up building like a working prototype called meme mage. um it doesn't really make that good of memes,
3:223 minutes, 22 secondsbut the the actual like engineering aspect of it was um was really fun. And so then I I was just hooked on cursor specifically like I I loved using
3:303 minutes, 30 secondscursor. I love building. And what I realized is that cursor is uh it's not just for for coding. Um as you're
3:383 minutes, 38 secondsworking with cursor because what I was doing a lot is as I was building I was uh having it create like docs and h having it create specs. you know the
3:463 minutes, 46 secondsproduct manager in me was like okay we need some documentation for what we're building so that when when I come back to this I can say uh how was it built
3:553 minutes, 55 secondslike if I want to add a feature instead of it just sort of having the LLM go and look especially because a year ago I think we were still on like sonnet 3.5 so they weren't as strong as they are
4:034 minutes, 3 secondsnow so if you didn't have it documented when it was built when it would go back to look at how it was built it wouldn't you know nearly be as it wouldn't be
4:104 minutes, 10 secondsright and stuff like that and then I realized okay well now I'm creating documents That's like a big part of what product
4:184 minutes, 18 secondsmanagers do. And cursor isn't really just for coding. It's really just a really good way to use uh an LLM on your
4:264 minutes, 26 secondsdevice. And so what I found myself doing is instead of going to chatubt.com or going to cloud.ai AI and prompting the
4:344 minutes, 34 secondsLLM there. If I had like a project where there was multiple steps and things that I wanted to like follow certain formats or or if I wanted it to create a
4:414 minutes, 41 secondsdocument that I could use later, I found that cursor was a much better way to use an LLM than using it in the browser. And so, um, for me, this is kind of awesome.
4:504 minutes, 50 secondsUh, ever since then, I've uh I've, you know, I still use cursor all the time. I use it for product work and for engineering work. Um, I'm the Cursor
4:584 minutes, 58 secondsambassador for Seattle and then now doing this session here today is like really awesome and full circle for me.
5:035 minutes, 3 secondsUm, so it's just awesome to be doing this with Cursor. It's this tool that got me kicked off on this whole journey.
5:085 minutes, 8 secondsIt kind of got me to start my own company. And so, um, I'm just really excited to kind of share what what I found from just, you know, thousands of hours of using this product and
5:155 minutes, 15 secondsspecifically how you can use it for for product work and, uh, and not just not just building. So, that we'll go ahead
5:225 minutes, 22 secondsand get started. Um, okay. So, the first thing to do is go ahead and download the starter files. So, if you click this, it'll download them into a zip folder.
5:315 minutes, 31 secondsAnd then you'll just need to unzip that. And now you have the real starter files.
5:385 minutes, 38 secondsAnd what we'll do is we'll go into cursor. So, if you already have cursor installed, then the first thing that you'll see when you open it up is this
5:445 minutes, 44 secondskind of option for uh a way for you to open up files. And so here a project is just a set of is just really a folder on
5:535 minutes, 53 secondsyour computer. And so when you are you know when you download like an open source app from the internet and then you want to run it in your uh in cursor
6:016 minutes, 1 secondall it is is it's just a folder. So it's just a folder of files and for like an app or something it's just a bunch of different files with code and ways that
6:096 minutes, 9 secondsit tells the code how to run all with each other. But if you're doing product work or you're doing really anything in cursor it's just really files on a
6:176 minutes, 17 secondscomputer. And so when you download those files, now we have this folder. What I'm going to do is I'm just going to open a project. And then we I just downloaded
6:256 minutes, 25 secondsthese starter files. Of course, I have a couple. So in yours, it'll just be starter files. And now I open that.
6:326 minutes, 32 secondsAnd so just step one is we have just all we've done is we've just opened a folder that has some different information in it. And then what we'll be able to do
6:396 minutes, 39 secondswith cursor is we'll be able to um talk to those files in a way that's so much easier than in a browser. So that's kind of the first thing is just you need a
6:486 minutes, 48 secondsfolder on your computer and that's where the files are going to live that we're going to work with as we go through this whole demo. So let's get oriented here.
6:566 minutes, 56 secondsUm the first thing to know so uh cursor has two kind of main modes. It has like an agent mode uh where you'll see like
7:037 minutes, 3 secondskind of in the middle uh where it's like a you don't really have a lot of visibility into the actual files versus here um we're in the editor mode. And so
7:127 minutes, 12 secondsthe first thing to do is just make sure that you are in editor mode where you have their files on the left and then we have our workspace here in the center and then we have kind of our our chat
7:217 minutes, 21 secondspane which is how we actually talk to the AI here on the right. And um just to kind of get oriented for what what what is this? What have we just downloaded?
7:297 minutes, 29 secondsSo the scenario here is that you are a product manager at a company called uh Beacon. So just generic product manager.
7:387 minutes, 38 secondsUm you have uh you have just joined this new team. Um they ran eight user interviews last quarter but they haven't
7:457 minutes, 45 secondsdone anything with them with that. They haven't done anything with them yet. And um you've joined your boss would really like you to kind of dive in like explore
7:537 minutes, 53 secondsthis space and then have some kind of working prototype in the next few weeks.
7:577 minutes, 57 secondsBut because we are AI powered PMS and we're using cursor we're going to go through all of it in the next like 40 minutes and then at the end of the time we'll we'll have time for more
8:058 minutes, 5 secondsquestions. So let's get into the scenario. So what we have here in cursor is we have some data that we're going to analyze.
8:148 minutes, 14 secondsUh we have some personas that we'll use.
8:178 minutes, 17 secondsWe have research which is that research that we did last quarter that we'll kind of review. And then uh we have some templates that we'll use to like translate one type of information into
8:258 minutes, 25 secondsanother type of information. Um and so just kind of this is all pretty realistic if you open it up. These are like real looking files. Um, one thing that's just kind of a good note is, uh,
8:368 minutes, 36 secondsall of these files, so the main kind of file or the main kind of text document that you work with when you're in, uh,
8:428 minutes, 42 secondswhen you're in cursor, uh, and you're doing document based work that isn't really codebased, uh, these are called markdown files. And so these are becoming much more standard in general.
8:518 minutes, 51 secondsIt's like a lot easier to translate something into markdown. If you're in Google Drive, you can download files as markdown files. Notion uh, was kind of one of the first like really big
9:009 minutesplatforms that really use markdown. like everything in notion is is basically really a markdown that's just gets formatted. And um I will say as you get
9:099 minutes, 9 secondsmore familiar with markdown it kind of becomes easier to read this but the first time it's like very intimidating.
9:149 minutes, 14 secondsWhat you can do in cursor is there's two things you can do. Um you can rightclick and then click open preview and this will show you those same files
9:229 minutes, 22 secondsjust in like a much nicer way. Uh but the only thing with this is that this is the most nicely formatted but you can't edit directly from this view. So if we
9:309 minutes, 30 secondsfor example we click here we can't edit although it will take us to that point or there's also an option up here that says preview where if we click preview
9:389 minutes, 38 secondsthen now we have another version it's not quite as nicely formatted but you can edit this directly. So, first thing,
9:449 minutes, 44 secondswe're working mostly with documents, not with code. They're in markdown files.
9:479 minutes, 47 secondsAnd then, if you want to view them in a way that isn't just sort of the raw markdown, the best way to do it is clicking this preview button up here.
9:539 minutes, 53 secondsAnd then that will uh that will just kind of show us uh how to that that that lets you edit the files directly and not have them in the sort of like raw
10:0210 minutes, 2 secondsmarkdown view. Okay. Um before moving to our first thing that we go through, are there any any questions in the chat to address or anything?
10:1110 minutes, 11 secondsUm, I think just wanted to call out that this recording will be shared along with the past recordings. Um, a lot of folks asking about that and that you don't need Cursor for Enterprise or paid plan
10:1910 minutes, 19 secondsto follow along with this demo. So, you can just be on the hobby plan or the free trial.
10:2410 minutes, 24 secondsCool. Awesome. Okay. So, let's go ahead and go to our first thing that we're going to go through here. So, we're oriented. We're in the folder. We have
10:3210 minutes, 32 secondsour chat pane open. And then, um, one thing to call out. So, one thing that's really awesome about Cursor, and I think it's it's one of my favorite things
10:4010 minutes, 40 secondsabout Cursor as a tool, is that you always have access to like every LLM that is publicly available, you can use
10:4710 minutes, 47 secondsin Cursor. Um, so like if you see GBT4 just came out a few days ago, that's in here. Opus 4.6 is in here. Um, if you
10:5510 minutes, 55 secondsuse a better model, it will like use your credits a little bit more quickly.
10:5810 minutes, 58 secondsBut in general, like it's just awesome that pretty much the day any uh new LLM comes out, it's available here in in cursor, so you can start using it right
11:0611 minutes, 6 secondsaway. Um I'm going to go ahead and use Sonnet 4.6. Um my it's a really good model. It's fast. You can really use any
11:1311 minutes, 13 secondsand all of them will work for this. I would say um the cloud models are my personal favorite. If I was doing like heavier work, I would use Opus, but for this demo, everything we're doing Sonnet
11:2211 minutes, 22 seconds4.6 6 is is amazing for product work um where you don't normally need like deep understanding of load logic and um and
11:3011 minutes, 30 secondsit's just a really good model and it's really fast and and because it's not the absolute top tier, it doesn't use your credits quite as fast. All right, so let's go ahead and do our first thing
11:3711 minutes, 37 secondshere. So we have all this all of our files and all of our documents over here, but what can we actually do with them? So for example, we have our
11:4611 minutes, 46 secondscompany overview document which is a little bit long here. Let's say we just joined this company and uh let's say this was a really long document. We
11:5311 minutes, 53 secondscould say um summarize and then one of the most important commands just to know for cursor is the just at. So if you at
12:0112 minutes, 1 secondif you just type the at symbol then this will just instantly reveal a bunch of different ways that you can provide context to the LLM. And so here um
12:1012 minutes, 10 secondsbecause the the company overview is like one of the first ones out here, it it's showing me that that's an option. But if I just start typing, it will really
12:1812 minutes, 18 secondssearch everything that exists in my whole folder and then give that here. So I'm going to say summarize company overview uh in two sentences.
12:2812 minutes, 28 secondsWhat does it do?
12:3212 minutes, 32 secondsSo now what's happening is I was just able to say, hey, we have this this document. Please look at this document and then just summarize it. So, if you if you've used an LLM on a browser or anything, which I'm sure everyone has,
12:4212 minutes, 42 secondsnothing too amazing here, but this is just to kind of get you oriented of how do we actually get this chat pane to talk to the files that are in this folder.
12:5012 minutes, 50 secondsOkay, so we we add files to get them and then that's that's really kind of like the the step for everything now um going
12:5812 minutes, 58 secondsforward is we just need to be able to show the chat show the LLM what files are in our system and then we'll be able to create new files and build on top of those as we go.
13:0813 minutes, 8 secondsOkay. So, instead of just reviewing one file, um, one thing that's also good to note is, uh, as we continue the conversation, it will kind of like fill
13:1713 minutes, 17 secondsup the context window of our LLM. It won't really matter too much for this,
13:2113 minutes, 21 secondsbut what I'm going to do is just for each command, I'm going to start a new chat, unless it makes sense to sort of continue the conversation. And so, what we just did is first we just had it look
13:2913 minutes, 29 secondsat one file on our computer, but we have this big research folder with eight interviews here. And these are, if you look into them, they're pretty long. And
13:3713 minutes, 37 secondsso, um, you know, as a good PM, you really would want to read these yourself. But let's say that you also wanted an LLM to give you, uh, like
13:4513 minutes, 45 secondsfeedback or or look for themes that you might have missed. Instead of just adding a single file, a single, um,
13:5113 minutes, 51 secondsfile, we can actually add an entire folder. So, what I'm going to do here is I'm going to say read all the files in our at research folder and then extract
14:0014 minutesthese things. Um, so I will go ahead and just if you're going if you're on this website, if you click this button, it will just copy the whole thing for you
14:0714 minutes, 7 secondsand then um I'll make sure that it calls out those out specifically. So we have this research folder. So read all the files in research and extract uh the top
14:1614 minutes, 16 secondsfive pain points, key quotes, any surprising or contradictory findings.
14:2014 minutes, 20 secondsAnd then we're going to do something else here. So one, we are looking at an entire folder. And then the other thing is we can't it's not just about reading
14:2814 minutes, 28 secondsdocuments, you can actually create new documents. So, we're going to ask it to save the synthesis as a research synthesis markdown file.
14:3614 minutes, 36 secondsAnd so, I'm just hitting enter here. And now the LLM is looking at it. It's got all the context there. And now it's just going to start reading those and it will
14:4414 minutes, 44 secondsput together an overall summary of of all of those files at once. And so, this is really cool. Um, if you are, you know, doing more work in cursor and you
14:5314 minutes, 53 secondshave right here we have like one folder with all this different um research. But let's say you could my personal like the way I mainly will use cursor when I'm
15:0215 minutes, 2 secondsworking on something is I'll create like a new folder for every project. And uh for each project what I'll do is I'll just kind of have anything that I create
15:1015 minutes, 10 secondsgo into that folder and then I can also start with all the information that I need in that folder. And what's awesome is that when I'm starting a project I
15:1715 minutes, 17 secondscan just say hey we're working on and what my personally I usually will just drag. So I'll just say hey we're working on this uh get context and then we'll
15:2615 minutes, 26 secondsstart working on it. And what's cool is that like what we're kind of starting to see is that this is just a really fast way for you to provide all of the
15:3215 minutes, 32 secondsrelevant context to your LLM all at once. And this is really hard to do if you are not using some sort of you know
15:4015 minutes, 40 secondsuh desktopbased app. If you are uh on chatgbt.com okay well yes we could uh you know put all these files in there
15:4815 minutes, 48 secondsand it will and it will do it. Um but now like let's say we come back or let's say that we generate a new document.
15:5415 minutes, 54 secondsthere's no way to like save that onto your chat. GBT um browser chat projects do exist which kind of get at this need
16:0316 minutes, 3 secondsof like having some kind of persistent information that you can use, but it's just really brittle versus here like this is just regular files on our
16:1116 minutes, 11 secondscomputer that were easy to get into here, easy to work with. We can create new stuff that will go into the same folder. And so really the name of the game and why these uh why these why
16:1916 minutes, 19 secondscursor is so awesome is that um it just makes it easy to provide context to your LLM. And that is kind of the the golden
16:2616 minutes, 26 secondsrule of of everything that you're going to do with AI is context is everything.
16:3216 minutes, 32 secondsthe the better inputs you're able to give it, the more information that's like specific to your project, the um the more you're able to tell it like
16:3916 minutes, 39 secondsexactly what you're working on and give it like really good source material rather than just saying, "Hey, my company does this." If you have a document that says, "Hey, my company does this." And it's really detailed,
16:4916 minutes, 49 secondsthen when the LLM is actually doing things, it will have much better information to work with to start with.
16:5516 minutes, 55 secondsUm, and so that's just kind of the the the real name of the game and the reason why this is so awesome is that we can just do that context engineering so much
17:0317 minutes, 3 secondsbetter than any other way because we're building out the system on our computer and those those all those files that we're working with are exposed right
17:1017 minutes, 10 secondshere in the in the tool itself. Okay, so uh our sonnet did a good job here. It
17:1817 minutes, 18 secondswent through it uh it read all eight interviews and it created this synthesis document and we'll go ahead and make that look nice.
17:2717 minutes, 27 secondsSo it gave us like this nice table. It gave us five pain points. It gave us these like actual quotes for every single one of those pain points. Um one
17:3517 minutes, 35 secondsthing that's kind of good to know a big question that people have in general is how can I trust the the things that the LLM are doing or how is how do I know
17:4217 minutes, 42 secondsit's not hallucinating? Um, well, what's nice is that it is actually giving direct quotes. And, um, there's something called the builder validator pattern. In real life, it's usually good
17:5117 minutes, 51 secondsonce you have an LLM produce some kind of work, have another LLM, like in another chat, say, "Hey, look at this um, like look at this report and then
17:5917 minutes, 59 secondshere are the raw research where it came from. Does it all look accurate?" Um, I will say that in general that kind of hallucination stuff is not it's not
18:0818 minutes, 8 secondsreally like I think where the models have improved so much that for this kind of like thing where it's all definitely in its context window. Um, you can rely on it a lot more. But that's a good way.
18:1718 minutes, 17 secondsA big question that PMs have around using uh AI for their work is how can you trust the outputs? Um, a good way is
18:2418 minutes, 24 secondsjust literally have another run with a separate LLM in like a new context window. Look at all of it and make sure that it's true. Um, and that's called
18:3218 minutes, 32 secondsthe builder validator pattern. We we won't do that here, but um, it's just kind of good to know and a really common question that PMs ask with using cursor
18:3918 minutes, 39 secondsfor product work. Um, okay. So, right off the bat, we have something that's like pretty good. And if we were trying to build this on our own, this would be
18:4618 minutes, 46 secondspretty hard. Um, like the actual themes themselves and then having all those quotes to support those themes. That's like a decent amount of work that we've
18:5418 minutes, 54 secondsbeen able to knock out right away here instead of reading all those interviews.
18:5818 minutes, 58 secondsOkay. So here we saw looking at Y I'm seeing like 10 people asked so I wanted to jump in. I think a lot of
19:0519 minutes, 5 secondsfolks are asking like is the cursor able to open Docs files directly? Do you recommend converting them to MD and do you recommend just porting them all
19:1319 minutes, 13 secondsdirectly into cursor or having it connect to maybe Confluence Jira Google Docs where the like source files live?
19:2019 minutes, 20 secondsYeah, great question. So to to this is like a this is probably one of the main questions is like okay we can do all this amazing stuff once we have the
19:2819 minutes, 28 secondsfiles in here but how do we actually get the files in here. So um we'll talk about that a little bit more later. Uh but the main way is that you are able to
19:3519 minutes, 35 secondsconnect your LLM to external data sources and um the workflow right now and I think that this will probably really improve over the the next year is
19:4319 minutes, 43 secondsthe collaboration layer of these types of documents isn't like amazing I would say for for product work. Um, right now it really is, um, you connect your AI
19:5119 minutes, 51 secondsto, for example, Confluence or Notion or or Google Drive. Um, it pulls that information in, you work on it, and then you have to push it back out. There
19:5919 minutes, 59 secondsisn't like a great way right now for you to uh like sort of have the LM work with the thing that's in the cloud directly.
20:0620 minutes, 6 secondsSo, that's kind of the the flow. um all of those like notion um uh Confluence, Google Workspace, um they
20:1620 minutes, 16 secondsall have what's called uh they all have MCPs which we'll talk about a little bit later and that's one way that you can connect your AI to tools. Um there's
20:2420 minutes, 24 secondsalso another tool called um a CLI which is command line interface which AIS are really good at working at working with those are kind of becoming like another
20:3120 minutes, 31 secondsstandard. So the answer is you connect your AI to the services, it pulls it in,
20:3720 minutes, 37 secondsyou work with it, and then you kind of push it back out. Um, and so there's still a lot of value to the things that you like choose to keep in here permanently. For example, like a company
20:4620 minutes, 46 secondsoverview document. This is just context that you're providing to the LLM that you don't necessarily need like push and pull. Um, or you might have like a lot of your own notes and things on your
20:5420 minutes, 54 secondscomputer that you don't need to be somewhere in the cloud. Um, although you should, we'll talk about how you can back them up with with GitHub so that they're still saved. Um, but yeah, that
21:0221 minutes, 2 secondsthat's kind of that's kind of the answer is you can connect to all those services, work with it, and then push it back out. And I imagine that there'll be better solutions for that in the future.
21:1121 minutes, 11 secondsUm, cool. Okay. So, we just looked so far all we've looked at is these documents, but what another really awesome use case for um product managers
21:2021 minutes, 20 secondsto use AI for is data analysis. Uh, AI is really, really good at data analysis.
21:2621 minutes, 26 secondsum like you know of course it's these these AI especially when you're in cursor they're kind of built to run or they're they're optimized to run code and so a lot of data analysis really
21:3521 minutes, 35 secondsdoes end up mainly being being code uh you're kind of doing different segmentation with the CSV AI is super good at that and uh it's really fun when
21:4421 minutes, 44 secondsyou when you kind of start getting into it you can say oh can you segment by this can we can we look at this over time you can do lots of different types of analysis that um would be very hard
21:5221 minutes, 52 secondsto do in like an amplitude dashboard or something or even more sophicic isticated analyses that uh would be something you'd have to get on your
22:0022 minutesanalyst road map. You can kind of start to do on your own. And what that is really here is that um the cursor can talk to basically any kind of file um c
22:0922 minutes, 9 secondsuh CSVs, PDFs, all of those types of files um pretty easily. So with this next one, what we'll do is we'll say
22:1722 minutes, 17 secondsanalyze this product funnel CSV that we have and then what's the biggest drop off in our conversion in the funnel?
22:2322 minutes, 23 secondsSo go and do this and then uh we'll just make sure it's pointed at the exact right file
22:3122 minutes, 31 secondsproduct funnel. So analyze our product funnel where is the biggest drop off and then what is the overall trial to conversion rate. So this is an example
22:3922 minutes, 39 secondsagain where you would download this you would provide as the LLM it would do the research and then you create like another document and push it up. Um,
22:4822 minutes, 48 secondsone thing that's kind of cool, uh, I'll just while it's doing this analysis is,
22:5222 minutes, 52 secondsuh, if you have a markdown file and you're working specifically in docs,
22:5722 minutes, 57 secondsthere is a really easy, the absolute easiest way to get it into docs is you rightclick and then you do paste from markdown and then boom, you have it in here.
23:0623 minutes, 6 seconds[clears throat]
23:0723 minutes, 7 secondsThat's the that's the that might be the in many cases maybe the like fastest path instead of like connecting to the MCP and and making it work is you can
23:1423 minutes, 14 secondsalways just uh copy and paste good old good old copy and paste and then once you have it in your system it lives there. Um, okay. So, we were able to
23:2223 minutes, 22 secondshave the LLM or Sonnet was able to do this uh funnel analysis looking at every step, how many users, what was the
23:2923 minutes, 29 secondspercentage that made it to each, and then it can even do an analysis here of uh like what exactly what's happening at each step, what's the percentage. Um,
23:3823 minutes, 38 secondsand what's cool here is when you like so this is this is something well right off the bat I would say this is necessarily easier easy to do um without the LLM but
23:4723 minutes, 47 secondswhat's really cool is if you have multiple data sources and you for example let's say you had um customer reviews and you had like some sort of
23:5423 minutes, 54 secondslike revenue data then you could give the LLM all that context and then you could say hey um we are noticing that the biggest drop off in our funnel
24:0324 minutes, 3 secondsconversion rate is at um you know one of these steps So the biggest step the biggest drop off is at the first
24:1024 minutes, 10 secondsintegrated connected whatever that is for this project. We notice that here we have a huge drop off where we go from
24:1724 minutes, 17 seconds75% or we go from you know 2,800 users to 1200. So we're losing uh more than half of our people in this step. Do we
24:2624 minutes, 26 secondshave anything in our uh customer reviews or do we have any tickets in Zenesk that are pointing to the same thing? So it can help you both get that uh
24:3424 minutes, 34 secondsquantitative analysis to do, but then what's what's really nice about LLM is that it can really handle like any kind of data source that you give it. And so
24:4224 minutes, 42 secondsyou can have it pull in different types of context um and different types of information to put together a more complete picture than just what the data shows automatically.
24:5124 minutes, 51 secondsWanted to jump in here. Um internally we create connected data bricks teamwide.
24:5524 minutes, 55 secondsSo I just have cursor generate all my SQL and then run it on production data and like generate insights and charts and all of that for me which has been an
25:0325 minutes, 3 secondsabsolute game changer. Also if I ever like download a CSV I just paste it directly. I'm like oh look at this data.
25:0825 minutes, 8 secondsThese are the three columns I care about. Give me the insights I want. So very very important for data visualization.
25:1425 minutes, 14 secondsYeah exactly. And I I I haven't used data bricks, but I've heard um multiple PMs kind of mentioned a very similar thing where that it's just once you have it connected, the types of analysis you
25:2325 minutes, 23 secondscan do that would otherwise be just so hard to do on your own become just like instantly unlocked. And I think for a lot of PMs, that's one of the most most exciting things.
25:3225 minutes, 32 secondsUm okay, so we ran one more command here where instead of having it look at the funnel data, we're having it look at NPS data. So this one is like um a mix of
25:4025 minutes, 40 secondsquantitative and qualitative. So here what it's doing is it is uh what we did is we act we specifically asked it to segment by ro and so here we're asking
25:4925 minutes, 49 secondsit to do a couple pieces. We're saying what is the NPS score but that might hide you know within different roles that are using this you know fictional
25:5625 minutes, 56 secondsproduct what types of users are giving these different types of NPS. So what we see is that like heads of customer support love it where like the head of
26:0326 minutes, 3 secondsproduct is kind of neutral on it. Um and so this kind of an analysis segmentation is something that becomes super easy to do once you once you have the data.
26:1226 minutes, 12 secondsOkay. Um one more thing of course you can also have it do uh like more like actual statistical analysis. So we have
26:2026 minutes, 20 secondsthese AB test results in our data. It is uh going to do a quick using the code that it knows to use. Um it'll actually
26:2826 minutes, 28 secondstell us if it's statistically significant. What's the lift? Um, I would say this is where uh you you can ask LLM to do it and it will give it to
26:3626 minutes, 36 secondsyou. What we'll talk about in just a second is how can you kind of make the AI your real partner uh in in this whole process. So here I'm just kind of showing what the capability is. In the
26:4526 minutes, 45 secondsreal world, you would use the AI. It would give you some ideas and you wouldn't necessarily trust it right off the bat or or it's giving you its read and it will probably be pretty good, but
26:5326 minutes, 53 secondsyou may have more context or more information about the product that you'd want to include in that analysis. So here Claude is saying um absolute lift
27:0127 minutes, 1 seconduh three percentage points relative lift 18% statistically significant good for the revenue let's ship it. So I would
27:0927 minutes, 9 secondssay you know you'd want to look at that yourself but now we've been able to do the analysis and uh it's even giving us like some other things that we could look for as terms in terms of guardrail metrics and stuff like that.
27:2027 minutes, 20 secondsOkay [clears throat] another cool thing.
27:2227 minutes, 22 secondsSo now uh we are going to move away from data analysis and we'll talk a little bit more about documents again. Uh one
27:3027 minutes, 30 secondsthing that is just really cool about what like using this system is that so far what we've done is we've just been
27:3727 minutes, 37 secondssaying hey do this hey do this and then the LLM is deciding what does it think the best format for that thing is. Uh in
27:4427 minutes, 44 secondsthe real world as a PM at your company you probably have specific formats or specific templates that you like your information to be presented in. And so here what we have is we have an
27:5327 minutes, 53 secondsexecutive email template, a notion template, a slack template. Um you could imagine you have a PRD template, a one-pager template. So now instead of saying, "Hey, just do this thing," we
28:0128 minutes, 1 secondcan say, "Hey, can you actually put it into this other kind this specific format that your company uses?" And what's cool is that within uh within
28:0928 minutes, 9 secondsthese templates, you can have a bunch of rules. uh like okay for this background context um
28:1628 minutes, 16 secondssection when the LLM is writing it uh what rules should it keep in mind when it's writing that so you can really make these templates like very good and and
28:2428 minutes, 24 secondsthey're not just templates they're really like almost guidance for the LLM on how to write almost any different kind of document and what's really
28:3228 minutes, 32 secondspowerful about this is that instead of just saying hey can you translate this type of uh you know this piece of information so here we have our PRD that
28:4028 minutes, 40 secondswe've been working on um we want to send an exec email kind of summarizing what we're going to do with this feature. We need to update our notion with like kind
28:4728 minutes, 47 secondsof a big wiki and then we want to send our team a slack message. If you were in chatbt or you know on the on a browser you'd have to say hey like first
28:5628 minutes, 56 secondstranslate this to this format. Hey translate this to this format. But because we're in our own system here we can just have it do all of that at once.
29:0329 minutes, 3 secondsSo please take the key points from our PRD and then put it into all those templates all at once and save it as a new file.
29:1129 minutes, 11 secondsAnd um what's what's really great about this and what makes this really different than like kind of anything else that you can do if you're not in
29:1929 minutes, 19 secondssort of incursor um is that let's say we we sent this executive email which has this very specific format um subject
29:2729 minutes, 27 secondswe're going to use like the bluff format which means bottom line up front. Let's say that we got feedback from our executive team or from our manager uh
29:3529 minutes, 35 secondssaying, "Hey, we actually like we want the you you didn't have this in your email that needs to be in there in the future." What's cool is that you
29:4229 minutes, 42 secondsactually have like a codified version of your template here in your system. So,
29:4729 minutes, 47 secondsyou can update that specific template based on real feedback. Uh so that the next time you run it, you you now have this reusable element within your within
29:5629 minutes, 56 secondsyour kind of overall system here. so that the next time you do it, it's much more powerful or just follows those rules more specifically. And this unlocks like really cool things. So if
30:0430 minutes, 4 secondsyou use like a tool like Granola or some sort of AI transcription app, you can have it, you know, run through your meeting notes. So let's say you prepped for a meeting with like specific
30:1230 minutes, 12 secondstemplate and then the meeting happened and then now you can give the LLM, hey, here's what happened in that meeting.
30:1730 minutes, 17 secondsAre there any updates to the template that we should have um that we should include so that next time we go into this meeting, we're more prepared? then it can update that template based on
30:2530 minutes, 25 secondsreal information with the actual people you're working with and then next time you prepare for a meeting now it's automatically updated with that context.
30:3130 minutes, 31 secondsSo what I'm kind of just trying to get at is when you have these pieces in your system then now you can work with them and modify them and reuse them in all
30:3930 minutes, 39 secondsthese different kinds of interesting ways um that build it up and really compound over time versus just restarting from scratch every single time.
30:4730 minutes, 47 secondsOkay, so we uh we got our three we got our Slack update message which is in the format that we want. We've got our um executive email and we've got our our
30:5530 minutes, 55 secondsnotion doc. So that's just showing how you can transform one piece of information into another piece using a template.
31:0331 minutes, 3 secondsOkay. Um now so far what we've we've done is we've really just said um hey Claude, hey Sonnet, can you go ahead and
31:1131 minutes, 11 secondsjust do this thing for me? And you know honestly a lot of product work does kind of you just need to put one type of information to another and it really can help with that busy work or can help you
31:1931 minutes, 19 secondsexplore data. Um where where you can really use these tools to be um like a partner instead of just sort of uh an assistant that's helping you do things
31:2831 minutes, 28 secondsis if you have them actually reflect back on you and ask you questions. So here uh we just translated that PRD. We uh we gave it we said kind of what we're
31:3631 minutes, 36 secondsgoing to approach and now we actually want to move toward building it. Well,
31:4031 minutes, 40 secondsbefore building it, let's actually uh review it, have the LLM ask us some questions about it so that when we go to build it, we know that there's no gaps
31:4731 minutes, 47 secondsin it. And one like really cool way to approach this is uh what I have here is I have um a few different personas. So,
31:5431 minutes, 54 secondsI have an engineering lead, I have a user researcher, and I have a VP of product. And the concept here is that each of these types of people and these
32:0232 minutes, 2 secondscould be modeled off of like real people at your actual company. Um like what types of questions are they going to ask or what are the things that they're going to look for? So for example, our
32:1032 minutes, 10 secondsengineering lead, he's going to think about every every feature is a system design problem. Um where where is data coming from? What where are the edge cases we might have not have considered?
32:1932 minutes, 19 secondsVP of product might be more business focused. And so what you can do is you can say, "Hey, please review this document from the persona of these kind
32:2732 minutes, 27 secondsof three fictional people so that I make sure that all of the gaps or anything like that in my PRD is covered and it asks you questions." And so this is a
32:3632 minutes, 36 secondsreally like powerful way for you to actually reflect the AI back on yourself so that it's asking you questions that you can fill out and end up just really
32:4532 minutes, 45 secondsfilling in those gaps that of course this isn't perfect. your real engineers and your real VP of product are probably going to ask slightly different things but it helps you cover those gaps so
32:5332 minutes, 53 secondsthat when you go into those meetings you're much more prepared and uh okay so let's do that so we're going to say review the PRD review it
33:0033 minutesfrom these three and then for each one uh basically give me a summary of what they said
33:0833 minutes, 8 secondsand and [clears throat] what's cool about this one is it very very much related to the tactic I mentioned earlier let's say that you did model these after like real people then when
33:1633 minutes, 16 secondsyou had a meeting or one-on-one with your manager and you have the transcripts, then you can say, "What types of questions does this person actually care about?" And then you could
33:2333 minutes, 23 secondsupdate these. Um, you can also connect your your AI to Slack, so you can get like your real message history with them. What kind of uh what kind of for
33:3133 minutes, 31 secondswhat kind of communication situ I've PMs really like that idea. They I've heard some people call it their secret weapon. Um, they have this like
33:3933 minutes, 39 secondsdossier on on people at their company that isn't in the cloud that helps them kind of figure out how to communicate with them. Okay. So, here it's it's doing this PRD from all those
33:4833 minutes, 48 secondsperspectives. And then what we'll do next once we have those perspectives is we'll say um like you might now it's like this big text document. What we
33:5633 minutes, 56 secondscould do is we could say hey can we uh can you please like ask me those questions or pull out the ones you think are most relevant and then we'll work through them here in the chat.
34:0534 minutes, 5 secondsOkay. So um while that's happening uh there's kind of some of the main ways that you can connect for PM work. um Google, JR, Confluence, Notion, Linear,
34:1434 minutes, 14 secondsthey all have um good MCPs that work really well. We won't cover too much in how to connect them right now, but I've included the links to how to set them up on this page.
34:2634 minutes, 26 secondsUm okay, so that's kind of the concept. I don't think we necessarily need to see it finish here. Um we'll go to our final last step here. Oh, it did finish. Okay,
34:3534 minutes, 35 secondsso now we have our our PRD review um from each person. strong, what's missing, and then you could read through this. Of course, you know, these are fictional personas. It's coming through
34:4434 minutes, 44 secondsthe LM, so not everything is going to be relevant, but it really I like in my personal experience, when you do do this, it does surface things that you may not have thought of that are
34:5134 minutes, 51 secondsactually really good to include in your document. And again, this is a part of the system that you could build out and uh improve and iterate on over time. And every time you make that improvement,
35:0035 minutesyou get to keep it forever. Okay, final demo here. Uh, and this is kind of related of filling in the gaps that you
35:0735 minutes, 7 secondsmight not have considered. So far throughout throughout this whole demo,
35:1135 minutes, 11 secondsI've been in agent mode. Agent mode is kind of like your main mode you'll mostly be in when you're using cursor.
35:1635 minutes, 16 secondsUh, it is just the one that doesn't really ask for too many permissions. It just does the work. And like what we've what we've been seeing is it's just been creating the files and not really like
35:2435 minutes, 24 secondsasking. And for most PM work, that is actually what you want. You don't want to have to like approve every line change. It's different than coding work where you you do want to see like the individual lines. Although I think a lot
35:3335 minutes, 33 secondsof engineers aren't looking at those too much these days either. Um, but what we're going to switch to here is we're going to switch to plan mode. And so
35:4035 minutes, 40 secondsplan mode is is really powerful for any kind of prototyping because what it does is it will take the information that you give it and it will actually map out a plan ahead of time. And so it'll say,
35:5035 minutes, 50 secondsokay, I need to build this PRD according to like this spec. What do I actually need to like what's the plan here? And
35:5835 minutes, 58 secondswhat what this does is it will actually surface if there's any questions to ask you where might the requirements be unclear and it will ask you. So it's kind of like working with your favorite
36:0736 minutes, 7 secondsengineer. Um you know that if you give an engineer a a bad spec or or you forgot a requirement then eventually when you get that thing back it is it is
36:1536 minutes, 15 secondsnot going to be what you wanted and now now you have to go back and look at the tickets and figure out what happened and and it's just kind of a headache. What's nice here is that uh when you're working
36:2336 minutes, 23 secondswith the AI, you can have it ask you those questions and then it will kind of help figure out what are the gaps in the requirements so that when it goes to
36:3136 minutes, 31 secondsbuild, there are many fewer of those gaps so the thing that actually ends up being produced is much closer to to what you actually want. And so um we're going
36:3836 minutes, 38 secondsto go ahead and basically say please go ahead and make a prototype of um the PRD that we have here. In the real world, we
36:4636 minutes, 46 secondswould have refined it based on the feedback from the last step. So that even by the time we get here, it's more high quality. Um, but here it's it's
36:5436 minutes, 54 secondsfound that it has a skill and it's going to go ahead and it's looking through this and it is now building out the plan. Um, and here to make a working
37:0137 minutes, 1 secondprototype, the the quickest way possible is we're just going to make this on like a single HTML page that gets formatted with um CSS and then has like a little
37:0937 minutes, 9 secondsbit of language, a little bit of logic with JavaScript. This is like the absolute fastest path to getting a working prototype. It's not it doesn't have a backend or anything, but this is
37:1837 minutes, 18 secondshow you can just visualize something really quickly. Um, and what we'll see here is it will actually build like a working a working dashboard um that we
37:2637 minutes, 26 secondscan actually click around in. And um one really like really awesome thing that you can do is uh let's say that we
37:3337 minutes, 33 secondsinstead of just having it build one prototype, let's say that there was like three different design directions we wanted to explore within the PRD. Uh this is something you could never ask a
37:4237 minutes, 42 secondsregular engineer to do, but with AI, it can build all of those variations at once and make it really quick for you to just explore uh those different options
37:5037 minutes, 50 secondsright away instead of having to just just do one, just do another. One of the best things you can do is because LLMs are, you know, non-deterministic, so you
37:5837 minutes, 58 secondsgive them an input and they're going to be a little bit creative with the thing that they end up producing, you can actually take advantage of that by having them produce multiple variations
38:0538 minutes, 5 secondsso that you can see which ones you like just kind of from that roll of the dice.
38:0938 minutes, 9 secondsOkay, so plan mode. Well, this is different than what we've seen before is it's actually gone into the PRD. It's come up with a plan here and it's kind
38:1638 minutes, 16 secondsof telling us exactly what its approach is. And what you could do here is you could review this before you actually click build and see if if everything made sense or if any requirements were
38:2538 minutes, 25 secondswrong. Um, in this case, it didn't have any questions, otherwise it would have surfaced them. And so now it has its to-dos that it'll use to track its work.
38:3238 minutes, 32 secondsWe could say we could add a new to-do if we wanted to like add a requirement or something. But here, I'm just going to go ahead and click build.
38:3938 minutes, 39 secondsAnd then with that, it's going to go ahead and build us our our working prototype. And so, uh, this is like a and what's cool is that like we're in
38:4738 minutes, 47 secondsour system here, right? So, we've been able to create this PRD. We can like give it any additional context that it might want in terms of like when it needs to create this PRD, like what
38:5538 minutes, 55 secondstypes of data should I be thinking about creating. Um, this is why I personally really recommend for product managers to just if you want to do prototyping,
39:0339 minutes, 3 secondslearn like the more powerful tools like cursor just because this type of context and like this overall information that we're able to
39:1139 minutes, 11 secondsbuild in this one system is just so much more powerful than something you could do in for example like lovable. Um, and so prototyping once you kind of get the
39:1939 minutes, 19 secondshang of it and there's like a few things to learn like just make an HTML page. um the the LLM in here can really knock it out of the park and then you have it in
39:2739 minutes, 27 secondsthe context of your project. Um which is why I I really recommend learning to do prototyping in here. And what's cool is that like all of it is sort of surfaced.
39:3639 minutes, 36 secondsAll of those um all the assumptions that it's making, all of the pieces of how the thing actually works and like what it's talking to, especially if you have like a slightly more sophisticated product than just like a onepage thing.
39:4639 minutes, 46 secondsAs a PM, it's very important to have that context uh in in almost in almost every case. even if it's like kind of a throwaway prototype, you still want to
39:5439 minutes, 54 secondslike have some understanding of how it's built because then when you're talking to engineers and things like that, you you can speak to that um in some way and
40:0240 minutes, 2 secondsit also just builds your technical skill in a way that if it's all kind of hidden behind like kind of a just prompt and build um you don't get that kind of exposure to what's what's actually happening.
40:1140 minutes, 11 secondsOkay, so this would probably be a good time. I think we have 15 minutes left.
40:1540 minutes, 15 secondsWhen this finishes, we'll go ahead and display like what the end um prototype looks like. But I think now if we want we can turn it over to Q&A and we can
40:2340 minutes, 23 secondscome back to this um working prototype is working through the steps here.
40:2840 minutes, 28 secondsAwesome. Um seeing a few different questions. One is around cloud code. I know you've talked about that two PMS before but since you've tried both do
40:3640 minutes, 36 secondsyou have any tips on when you tend to use one versus the other things it works well at um kind of terminal based versus ID based. Would love to hear your thoughts and then I can add.
40:4540 minutes, 45 secondsYeah. So I I of course I am I know I'm the curse ambassador. Oh, I forgot to show I have a cursor hat which I got from being an ambassador. Um, I like
40:5340 minutes, 53 secondsboth tools. I think both are like kind of this uh this ondevice LLM that's very strong. Um, I would say cursor does have a few benefits that are are pretty nice.
41:0341 minutes, 3 secondsUm, it's much nicer to look at like this side panel. Um, so for example, if I were to use cloud code in in this
41:1141 minutes, 11 secondsproject, then I would run it with dangerously skip permissions. And um it's just you're in the terminal and like the everything that you do is just not like the same kind of polish with
41:2041 minutes, 20 secondsformatting and things like that. So like it's a little bit easier just to initially approach um when you when you see it in cursor. Um I would say the
41:2841 minutes, 28 secondsspecific differences um where I use cursor. I really love cursor for prototyping. I think it is um just much easier to provide context. Cursor
41:3641 minutes, 36 secondsactually has like a lot of optimizations within it that make it better at prototyping. For example, it will index your entire codebase. So like it kind of
41:4441 minutes, 44 secondshas like a backend way where it can do searching through the files um better than cloud code whereas cloud code can really only do like like it matches strings and like does like text search.
41:5441 minutes, 54 secondsUm so both are good. I think I I like to cover both because different people have different access to them at their companies. Um and the other kind of major benefit of cursor is that you have
42:0342 minutes, 3 secondsaccess to every model whereas in cloud code of course you only have access to the cloud models. Um, so for prototyping and things where it's really helpful to be developing and where I want to be
42:1142 minutes, 11 secondsable to use different models, that's when I turn to cursor. Um, and I use it for all the types of work that we did here really works well in both. And it
42:1942 minutes, 19 secondskind of depends like what UI you like more and what you're more comfortable with. Awesome. Thank you. I don't know, Chris.
42:2542 minutes, 25 secondsDo you did you have anything else to add?
42:2842 minutes, 28 secondsYeah. Um, I think that getting some questions like [clears throat] similarly around just like what um can cursor do
42:3542 minutes, 35 secondsthat cloud code can't? And I think that a lot of my answer has been that cursor is very integrated with the software development life cycle more so than some
42:4342 minutes, 43 secondsof the other tools are. And so like it's just much more easy to interact with your developers, your designers through cursor. Um we also have a lot of like
42:5142 minutes, 51 secondsadvanced tech advanced functionality that is not yet available in some of the other tools like automations, cloud agents which I don't know that we'll get
42:5942 minutes, 59 secondsinto today, but you can kind of look at those on our website to see what use cases um are available there. So, um,
43:0543 minutes, 5 secondsthat's, yeah, that's my that's my quick answer.
43:0843 minutes, 8 secondsAwesome. And then seeing around just general like when do you typically use plan mode versus agent mode versus ask mode? Folks are very curious.
43:1643 minutes, 16 secondsYeah, good question. So, I would say so yeah, we have we have these like couple modes down here. We have agent plan. I I've actually never used debug and ask.
43:2543 minutes, 25 secondsUm, I agent I will do them like that's where I live most of the time. Um,
43:3043 minutes, 30 secondsbecause even if it doesn't need to touch a file, it usually won't. ask is like if you just have a question but you don't want to touch anything. Uh that I think
43:3743 minutes, 37 secondsis much more helpful for coding projects um where you wanted to explore because sometimes you'll say like oh this is broken. Can you tell me what's happening? And if you're in agent mode
43:4543 minutes, 45 secondsit'll be like oh I'll just fix it. But maybe that's not really what you wanted.
43:4743 minutes, 47 secondsYou want like an understanding of why it's broken. Um whereas in ag in ask about it will stop. I will use plan mode when it's something that like I really
43:5543 minutes, 55 secondswant to make sure like I want to have some input into what the thing that's going to produce is that I feel like it's hard for me to provide upfront or where I think that there might be gaps.
44:0544 minutes, 5 secondsUm, so I would say I live in agent mode like 95% of the time, but if it's like if I'm going to have it go do a much bigger piece of work that's going to be multiple steps, then I'll do plan mode,
44:1544 minutes, 15 secondsverify that it kind of has everything in there and then kind of let it run.
44:2144 minutes, 21 secondsOkay, really quick. It looks like we have this done. So, I'll say I'll ask if it can open it for me.
44:2944 minutes, 29 secondsOne thing that's well, let's see if this works before I say it's really cool.
44:3344 minutes, 33 secondsOkay, cool. So, one thing that's awesome is that when you are on your uh when you're using these ondevice LLMs, they have like access to your computer. So,
44:4144 minutes, 41 secondsthey can do things that are like a little bit surprising. So what what I did is it created this HTML file and then that's here but like if I just open
44:4944 minutes, 49 secondsthe HTML here like I can't view it. Um and I could there is a browser in cursor but I would have to like spin up a server but you can what I can do is I
44:5744 minutes, 57 secondscan just have it open it like the way I need to open this file is in the browser and I can actually just say hey open it and there's a command to open files
45:0545 minutes, 5 secondsdirectly in your browser. And so I was able to just do that and so that's helpful if you have like a bunch of files it can open all of them once all of them at once in your browser. If you have a bunch of images, it can open all
45:1345 minutes, 13 secondsof those at once. So, there's like a slightly different like uh mindset that you have when you're using these LLMs that are on your computer because they
45:2045 minutes, 20 secondscan just do things that you might not otherwise expect them to be able to do.
45:2345 minutes, 23 secondsLike anything any manipulation or clicking or like almost anything that can be done on a computer, they can do.
45:2845 minutes, 28 secondsSo, very small aside, but here's the here's that dashboard that ended up making. And of course, from here, we could always say like, oh, tweak the
45:3545 minutes, 35 secondscolors, um things like that. But pretty pretty nice first pass. And um this stuff like actually works and it came up
45:4245 minutes, 42 secondswith like actual mock data here that looks pretty nice and we can like filter by different people. So pretty decent first pass. Um
45:5145 minutes, 51 secondsand a lot of that is because the the spec itself was pretty detailed to begin with. Okay. So that that that officially concludes uh this whole demo if you want
45:5945 minutes, 59 secondsto do it on your own. Um and so we were able to synthesize reviews, do a data analysis, PRD um and then eventually build an actual working prototype. So,
46:0946 minutes, 9 secondsthat kind of concludes the the official demo that we we'll go through if you want to do it at home.
46:1446 minutes, 14 secondsAwesome. I've seen some folks asking questions about security. Is there any concerns about kind of connecting all your internal tools? Maybe we can touch on it, Kristen?
46:2646 minutes, 26 secondsYeah. Do you do you want I guess Carl,
46:2846 minutes, 28 secondsdo you want to answer that quickly and I can give my two cents as well?
46:3146 minutes, 31 secondsI actually would probably like this is an area where I'm super curious what the what the official cursor answer is. It is a big question. Um, I think one thing for me is because I'm I mostly hear
46:3946 minutes, 39 secondsabout it from PMs who have this problem versus me myself having this problem because I'm just kind of letting it rip on all my files. So, I'm curious uh what
46:4746 minutes, 47 secondsthe what kind of what Curser's guidance is on this.
46:4946 minutes, 49 secondsYeah, all of the MCPs that we have available through Curser are kind of vetted by uh Curser and those third parties um to make sure that they're
46:5746 minutes, 57 secondssecure. I think that a lot of it also has to do with um if you are working within a team or an enterprise, you'll have settings that are be that are that
47:0547 minutes, 5 secondsyour team is able to set to make sure that those um that what you're sharing through those those MCPs are intentional. Um so we do have a lot of
47:1247 minutes, 12 secondssecurity settings and you can actually find I'll I'll type a link here um to direct you to a page on Kurser's website that goes into more detail on this.
47:2447 minutes, 24 secondsAnd then I did drop some resources in chat. I saw folks asking about like model selection best practices um that how to create skills rules. We've had a lot of sessions on that. So I would
47:3247 minutes, 32 secondsrecommend registering since we probably don't have time to cover it all in 10 minutes. Um but yeah, Carl, did you have any kind of skills like best practices?
47:4147 minutes, 41 secondsUm how how do you think about setting up and maybe those different personas? I saw a lot of interest in that as well. Yeah. So uh the best skills like Okay,
47:4947 minutes, 49 secondsso first of all, there are some really good skills marketplaces. So there's one that Verscell just came out with called skills.sh. SH um and the absolute first
47:5847 minutes, 58 secondsbest skill to install is find skills and not surprisingly it's the number one most installed and then you can say is there a skill for data analysis is there a skill for this thing what skills do is
48:0748 minutes, 7 secondslike uh they basically give your LLM more powers than it would normally have so it for example um if you give it like
48:1448 minutes, 14 secondsa data analysis skill then like for example when we asked it to do the AB test analysis earlier it did know how to do it but let's say you wanted to do
48:2248 minutes, 22 secondslike more sophisticated analysis it may or may not actually have that like within itself, but maybe in the skill it defines like here's how you can do this
48:3048 minutes, 30 secondscertain type of regression test or things like that. And so I would say it really is kind of context dependent. Um the the one that was just used though
48:3748 minutes, 37 secondsthat I will call out that's probably my absolute favorite skill is the front-end design skill. And um so what that is kind of why that prototype ended up not
48:4448 minutes, 44 secondslooking too generic AI. The front-end design skill is is really awesome and really helpful. Um, so I would say download the find skills skill and then
48:5348 minutes, 53 secondswhen you're actually working, uh, use that to see if there's a skill for what you need. And then the other thing is the best skills and the most useful skills are going to be the ones that you
49:0249 minutes, 2 secondsjust actually build for yourself. And so um, for example, we had this uh, we said please review this file against these personas. We could have uh, we could
49:1149 minutes, 11 secondsmake, for example, and you can just literally say, please make me a skill that does this. Um, we could have like a review
49:1849 minutes, 18 secondsuh or like persona review skill, which of course I don't have built here. And then the instructions would be grab all the personas from my personas folder and
49:2649 minutes, 26 secondsthen run it against this document. So most of the time it's like when you find yourself repeating any kind of work um or you're you have a workflow that has like a bunch of different steps,
49:3549 minutes, 35 secondscodifying that into your own skill is almost always going to be like your absolute most useful skill. And one thing that's cool and that I've heard a lot of PMs doing and it really shows
49:4349 minutes, 43 secondslike a lot of leadership is if you are the person kind of like building helpful skills at your company because a lot of times they might be company uh dependent or it's helpful to standardize things.
49:5149 minutes, 51 secondsIf you build a really cool skill,
49:5349 minutes, 53 secondsthey're really easy to share because a skill is just a literally a text file.
49:5749 minutes, 57 secondsUm so you can share that skill with others and then they can use it. And so I would say yeah build your own, share them, experiment with them. Um there's not necessarily like a guidance of like
50:0650 minutes, 6 secondswhat's the absolute best skill. It kind of depends what you need it for.
50:1050 minutes, 10 secondsAnd then someone asked like if they build this prototype, it's running on localhost, how can they actually deploy it and share it with their team?
50:1750 minutes, 17 secondsYeah, great question. So the best way to do this is with um CLI tools. So I kind of mentioned earlier there's different
50:2450 minutes, 24 secondsways you can connect your AI to uh different services. The the easiest way to do this is there's two CLIs. So and if you just say to your LLM, hey,
50:3450 minutes, 34 secondsdownload this CLI and then this one, it will do it. So the first one is GitHub. So in general you just need your files,
50:4050 minutes, 40 secondsyour code, whatever you have it has to be, you know, pretty much it has to be in GitHub or somewhere where the the code lives. And then the second one is
50:4750 minutes, 47 secondsVersell. Um Verscell is just uh it has a really good CLI and if you just tell the LM like okay here's my code. It lives in
50:5450 minutes, 54 secondsthis GitHub. Um and you don't even necessarily need to tell it that if you also have the GitHub CLI and you say help me deploy this, it will use the Verscell CLI and then it will deploy it.
51:0351 minutes, 3 secondsUm, and that is just the absolute the absolute easiest way to deploy is with GitHub CLI, Versel CLI, all of those deployment headaches. You can just get
51:1151 minutes, 11 secondsthe AI to do it for you and it's very very good at using those tools. Um, and that that will get you to like what what we have here. If with those tools, I
51:1951 minutes, 19 secondscould have it deployed in like five minutes. So, um, it takes the headache of deployment and like all the configuration of variables and all that stuff. You just do it straight from your computer through the through the CLI.
51:2951 minutes, 29 secondsYeah. Plus one to all of that. GitHub and Versell. Internally, we had Rio, our designer, create baby cursor. I don't know if you missed [clears throat]
51:3651 minutes, 36 secondscursor.com, but you can kind of see an interactive version of cursor. Um, and that has a lot of the core like ID components, um, agent chat windows and
51:4451 minutes, 44 secondsso forth. And so it makes it super super easy for people internally to say, hey,
51:4851 minutes, 48 secondsbuild a prototype changing XYZ, and it actually reuses all our UI schema in the simplified way to convey ideas. Um, not saying that you guys should go ahead and
51:5651 minutes, 56 secondsbuild baby cursor, but um, I think that's kind of something we did internally to make it really easy to kind of prototype and showcase ideas.
52:1152 minutes, 11 secondsUm, great. I can also bring up some questions I'm seeing. I think that there's a lot of questions around just like generally organizing file structures and being able to share
52:1852 minutes, 18 secondsacross teams. Um, can you maybe explain how you think about your organization? Let me see.
52:2652 minutes, 26 secondsI might I might actually have something else. Yeah. Okay. So, um Okay. Sorry. This is this is related to cloud code,
52:3352 minutes, 33 secondsbut it's the same same concept. Um so,
52:3652 minutes, 36 secondsthere's a if you go to PM OS, uh I have kind of like my preferred way of organizing it. So, the the the biggest questions and they did come up in the
52:4452 minutes, 44 secondssession are uh what what how do I connect to my external tools and then how should I organize my stuff? Um, this is like a good way that
52:5352 minutes, 53 secondsI approach it where basically you have like the the main concept is figure out what are like your context files that don't change that often. Um, so those
53:0153 minutes, 1 secondare like your knowledge like those are things that you just want to be able to reference and then where can you have a place for your working files to go as you're actually working on a project.
53:0853 minutes, 8 secondsAnd so what I called out is um I really think that like having a project folder is very uh very helpful. So anytime you start a new project, you start a project
53:1653 minutes, 16 secondsfolder. So in your projects folder, you start a new folder and then you kind of drop everything in there. And so you that's where you can provide all the context up front and then as you're
53:2453 minutes, 24 secondsworking on a project, anything new that you get created will also go into that same folder. Um and then so now you next time you come back to that all of the context, all of the work that you did,
53:3453 minutes, 34 secondsthe initial the working documents, it's like really quick to get the AI just to give full context on everything that you're working on. Um, so it's kind of
53:4253 minutes, 42 secondsabout like figuring out what are just the static files that you want to be able to reference and then how do you want to organize your actual working stuff. Um, and yeah, this this /pmos is
53:5153 minutes, 51 secondsa pretty good example. Um, if you go to this website at the very bottom, um,
53:5653 minutes, 56 secondsthere are there are like a blank OS you can download. So I have an example one that shows you how to use this or you can
54:0454 minutes, 4 secondshave a scratch that you could use to kind of have as like a starting place. Great.
54:1354 minutes, 13 secondsCool. One last thing I'll call out um before we maybe get to our final question. I have uh I built something completely free. It's called um cursor
54:2054 minutes, 20 secondsfor PMS. So the way it works is uh it is like an interactive cursor course. So you download files just like we did
54:2954 minutes, 29 secondstoday and then you load them into cursor and then the AI in cursor will like tell you the things that you should do. Um so it'll be like okay here's how you at
54:3654 minutes, 36 secondsreference a file. Here's how you do this. how you how you do this. And so,
54:3954 minutes, 39 secondsum, people really like this completely free and it's just a really good way to like get oriented into all the things that you can do with cursor that are a little bit more advanced than what we
54:4654 minutes, 46 secondsdid today. And, um, the cool thing is it's literally all in in cursor itself using realistic files. So, if you want to go deeper, uh, people, this is
54:5554 minutes, 55 secondsprobably one of the best things I've ever built. People really like it. Um, it's cursorforpms.com. No email even, completely free.
55:0355 minutes, 3 secondsAwesome. Well, with that, I think covered most of the questions. Sorry if we couldn't get to yours. We will share the recording after the call along with
55:1155 minutes, 11 secondsyour website and the guide to follow along um with the demo. And thanks again, Carl, for sharing.
55:1655 minutes, 16 secondsYeah, thank you so much. I'm easy to find. You can find me on LinkedIn, Twitter. If you have any more questions,
55:2155 minutes, 21 secondsgo ahead and shoot me a shoot me a message and I'm more than happy to reply. Awesome. Have a great Wednesday, everyone. Bye. All right. Thanks for having me.