---
layout: default
title: About
permalink: /
---

{% capture nate_content %}
I'm Nathan Contino. Some call me... Nate.

Resident of the White Mountains of New Hampshire.

Computerman. Writer of [developer documentation](/writing/). Published [author](https://magpi.raspberrypi.com/books/camera-guide-2nd-edition). Developer of [Periklyne](https://periklyne.github.io) and [Cnoön](https://cnoon-app.github.io). [Retro-futurist](https://tanglefootcycles.com/musings/retro-futurism/).

I enjoy:

- reading
- writing
- teaching
- coding
- bicycles (hacking and riding, not racing)
- hiking
- (trail) running
- coffee, espresso in particular

Not necessarily in that order.
{% endcapture %}
{% include photo-section.html
   src="https://raw.githubusercontent.com/nathan-contino/images/refs/heads/main/images/nate-and-mandarb.webp"
   image_jxl="https://raw.githubusercontent.com/nathan-contino/images/refs/heads/main/images/nate-and-mandarb.jxl"
   alt="Nathan Contino, fabled founder of this website."
   fetchpriority="high"
   content=nate_content %}

Check out my projects and writing on [GitHub](https://github.com/nathan-contino).
Befriend me on [Mastodon](https://mastodon.social/@ncontino).
Even better, contact me via email at <code class="email-address">ncontino<span class="antispam">_no_spam_</span>[at]lambdalatitudinarians<span class="antispam">_reject_</span>[dot]org</code>.

I mostly read RSS feeds instead of using social media.
If you're interested in trying this out yourself, check out the [feeds](/blogroll.opml) and [podcasts](/podroll.opml) that I follow.
And consider [subscribing to this site's RSS feed](/feed.xml).

Some recent blog posts:


{% for post in site.posts limit:3 %}
   {% include post-card.html post=post %}
{% endfor %}


{% capture meg_content %}
This is Meg, my travel companion.
We often ride bikes together.
Read about it in the [outside blog](/blog) section of this site.
You can also check out [Meg's personal web](https://mharnold13.github.io/index.html)[site](https://baconmeggcheese.bearblog.dev/blog/).
{% endcapture %}
{% include photo-section.html
   src="https://raw.githubusercontent.com/nathan-contino/images/main/thumbnails/images/mug.webp"
   alt="Mugz in her natural habitat."
   container_class="other-hero-photo-container"
   img_class="other-hero-photo"
   fetchpriority="high"
   content=meg_content %}
