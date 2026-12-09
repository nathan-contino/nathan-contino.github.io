---
title:  "Something is Rotten in the State of Podcasting (And a Potential Fix, Periklyne)"
date:   2026-12-15 15:13:13 -0500
layout: default
categories: techblog
---

I've been an avid podcast listener for at least a decade. For most of that time, I listened to podcasts using Pocket Casts, a very nice cross-platform podcast app. When I used an Android phone for a couple of years, I used AntennaPod and loved it. Over the years, Pocket Casts has gradually annoyed me more and more. I didn't like being pushed onto the Discover page, and I didn't like Pocket Casts collecting information about me to help target dynamic ad insertion. I've also come to want a few features that Pocket Casts obviously won't deliver. AntennaPod has publicly declared that they have no intent to create an iOS port any time soon. This year I finally broke and decided to just make my own podcast app instead.

So today I'm introducing Periklyne, a podcast app that I made specifically for my own use case.

<!-- readmore -->

## Makes Your Audio Gooder

Podcasters have to pay the bills, I understand. So they sell ad slots. I do not begrudge any podcasts with 'ad reads' -- many podcasts I respect do this! _ATP_, _The War on Cars_, and older episodes of _The Weekly Show_ and _99% Invisible_ all have ad reads that feel respectful to the listener. Sure, I skip them a lot of the time. But I've actually listened to a fair share of them when my hands are busy (cooking, painting, mountain biking on a gnarly trail) and I've even used the referral codes a few times to support my favorite podcasts. I often wish ads elsewhere were more like ad reads: no frills, just the host reading some facts about something that they (supposedly) recommend.

Dynamic Ad Insertion is an abomination. It's basically just radio and TV ads in my podcasts, and subject to the exact same [loudness war](https://en.wikipedia.org/wiki/Loudness_war) as those kinds of ads. The audio is often incredibly loud compared to the source podcast, the delivery is spammy and annoying, often using strange noises to catch your attention and distract you. These ads have no respect for podcast listeners, and anyone who puts them in their podcast obviously has no respect for podcast listeners either. And of course, once a podcast gets one dynamic ad, there's a tendency to stack up 2 or 3 or 4 or 5 ads in the same slot, since more ads = more money and the podcast doesn't have to do any work itself except for identifying places to put the ad (though increasingly a lot of podcasts seem to just dump dynamic ads randomly in the middle of sentences).

Fortunately the shitty parts of Dynamic Ad Insertion make these ads incredibly easy to identify. And what we can identify, we can skip. Automatically. So Periklyne finds ads, and lets you automatically skip them, or at least intelligently skips the entire ad when you hit the skip button, instead of forcing you to mash the skip button and then back up to wherever your podcast resumes.

<div class="app-shots">
  <img src="/assets/images/periklyne/player-ads-dark.jpg" alt="The Periklyne player, with ads marked on the scrubber." width="600" height="1303" loading="lazy">
  <img src="/assets/images/periklyne/episode-ad-map-dark.jpg" alt="An episode page that shows where the ads are before you play." width="600" height="1303" loading="lazy">
</div>

I am particularly proud of the _whoooshizip_ sound that plays when Periklyne automatically skips an ad. There are few things more pleasing than hearing that sound and knowing you've been spared wasting 30-90 seconds listening to disrespectful ads.

## Transcripts

Apple OSes have a really nice transcription framework. So it's quite easy to generate a transcript for any podcast right on your device. It follows that it's nice to be able to search in a transcript, or open up the transcripts section of the Now Playing screen if you're not sure what a host just said (but don't want to scroll back in the audio). No, the transcripts aren't always perfect. But they're good enough to be vaguely helpful, and they even help to detect ad reads for smart skips. There is one caveat: if you have an older iPhone like my beloved iPhone 13 mini, generating transcripts is slow, can heat up your device quite a bit, and each transcript can take 1-2% of your battery. I think that's an acceptable tradeoff for the benefits; if you don't, you can always disable transcripts.

<div class="app-shots">
  <img src="/assets/images/periklyne/transcript-search-dark.jpg" alt="A search for the word mall inside an episode transcript." width="600" height="1303" loading="lazy">
  <img src="/assets/images/periklyne/library-search-dark.jpg" alt="A search for the word mall across every transcript in the Library." width="600" height="1303" loading="lazy">
</div>

## RSS-First

Most podcast apps have a Discover page. You'll immediately notice that Periklyne does not. Why? Because I don't want to run my own podcast index. There are plenty of places on the internet to find podcasts. You most likely already have a list of podcasts that you follow. Adding a podcast to Periklyne is simple: type the podcast's name, its website, or its RSS feed into the Add form on the Library page. Name searches use Apple's podcast directory, so you don't need to go hunting for feed URLs.

If you want constant recommendations of new and related podcasts, this isn't the app for you. I never discover podcasts through my podcast app, so I find (pay-to-win) discovery pages useless at best, distasteful at worst. It's a big part of why I left Pocket Casts. If you really want a discover page, Pocket Casts and Overcast will serve you well.

## No Automatic Downloads

This one is probably controversial. I manage my podcast inbox like I manage my RSS feed reader (and like many people manage their email inboxes): I manually download things that look interesting to me. I don't automatically download anything because almost no podcasts are so reliably good that I always want to listen to them. In fact, I find automatic downloads in Overcast really annoying because when you first install the app on a device with a collection of followed podcasts, it tends to hammer your phone with dozens of simultaneous downloads.

<div class="app-shots">
  <img src="/assets/images/periklyne/inbox-dark.jpg" alt="The Periklyne Inbox, with a tab for each Library folder and a download button on each episode." width="600" height="1303" loading="lazy">
  <img src="/assets/images/periklyne/downloads-dark.jpg" alt="The Downloads tab, with one episode downloading and one ready to play." width="600" height="1303" loading="lazy">
</div>

If enough people want automatic downloads for podcasts, I'm happy to add the feature (just let me know you want it with an email). But it won't be on by default!

## Make Podcasts Social with Podrolls

I love getting podcast recommendations from my friends. I used to love seeing friend music listening activity in my sidebar in Spotify. It would require a lot of infrastructure and personal data to show you friend listening activity in Periklyne. But if you just want to keep track of your friends' podcast _follows_, all you have to do is get them to post an OPML file (and hopefully keep it updated) somewhere on the 'net. I host mine here at [podroll.opml](/podroll.opml). If you like the idea, post your own, then shoot me an email and I'll give you a follow.

My first try at social friend follows is very low-maintenance and distributed. If people seem to like the idea, I'll consider creating some kind of index of podrolls, with a setting to publish and update your own right in the app. But I'll always support the distributed way, because I think people ought to host their own.

## OLED Black and Mini-Friendly Themes

This one is literally just bikeshedding on my part: I hate seeing the bezel between the edge of my phone screen and the edge of the device. True `#000` OLED black themes make that bezel practically invisible. And thanks to ballooning device sizes, no podcast app supports a text size small enough to look good on my iPhone 13 mini screen. Don't worry, big phone lovers: there are a bunch of text size (and font) settings that should please everyone. But I've kept the padding minimal and spent extra care to make sure that even the smallest supported screens still look good. Though be warned, iPhone Duo owners: I don't have a spare $2k or any desire to buy an iPhone Duo myself, so I won't make any promises about the quality of the iPhone Duo version of the app. All I can say is that the app is 'optimized' for the iPhone Duo and it looks OK enough on a simulator.

<div class="app-shots">
  <img src="/assets/images/periklyne/settings-dark.jpg" alt="Periklyne settings in OLED black, with theme, font, and text size options." width="600" height="1303" loading="lazy">
  <img src="/assets/images/periklyne/settings-light.jpg" alt="The same Periklyne settings in light mode." width="600" height="1303" loading="lazy">
</div>

## Free as in Free to Leave

Switching between podcast apps is a goddamn nightmare. For weekly topical podcasts, it barely matters -- you just pay attention to new episodes when they drop in your feed. But if you listen to old episodes of a podcast (the _Prancing Pony Podcast_ and _The History of English_ come to mind for me), or bounce around like I do with old episodes of _99% Invisible_ or _Switched on Pop_, losing your listening history _sucks_. Why on earth isn't there a basic format, maybe CSV-based, for listening history imports and exports? Lock-in, that's why.

And that's why Periklyne lets you easily import your listening history from AntennaPod, Pocket Casts, and Overcast. I also provide a CSV-based export of listening history. Unfortunately nobody (except me) actually imports this format. But at least you'll have your listening history somewhere other than a hidden SQLite database.

## What's With the Name?

It's from Neal Stephenson's _Anathem_, which makes up a lot of words:

> **Periklyne**: An open area in the ancient city-state of Ethras, home to the market, where Golden Age theors were wont to congregate and engage one another in Dialog.

Listening to podcasts and reading blogs via RSS, I sometimes get a glimpse of a better internet, something distributed and meritocratic like the Nets in _Ender's Game_. Of course that sort of ideal never survives contact with the real world... but I love the idea of a place where great minds can come together to come up with even better ideas as a group. So I decided that podcasts are kind of like distributed dialogs. And where do all of those dialogs happen? _Periklyne_.

## TL;DR

[Periklyne](https://periklyne.github.io) costs $5 a year, or $20 once, for life. It's ([a tie for](/techblog/2026/12/15/cnoon/)) my first real Apple app, so it won't be perfect. But I already use it every day, so if you email me about a bug, it'll probably annoy me so much I'll have to fix it. There's a two-week free trial. Give it a shot and see if you like it more than your current podcast app.
