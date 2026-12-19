<!-- chunk 1831.84c922196771ac4e.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /networking-and-the-web/what-is-a-browser/hero.png | The rendering engine architecture of a web browser. | 2400x952

I feel pretty confident in saying that the browser you are using to read this article is the most complex piece of software you use on a daily basis. It is essentially an entire operating system running inside another operating system.

At it's core, a browser is an engine for parsing HTML, CSS and JavaScript, and rendering web pages according to a set of standards. That would be complex enough on its own, but they also have to handle networking, security, caching, executing JavaScript - and they need to do all of this super, super fast.

---

The best way to appreciate this is to follow a single page from the moment you hit enter to the moment pixels appear on your screen. Along the way, we'll meet most of the pieces that make a browser a browser.

## The parts of a browser

Before we begin, let's look at the overall architecture. A modern browser isn't a single program but a collection of cooperating components:

- The **user interface** is everything around the page: the address bar, tabs, back button and bookmarks. It's the part we think of as the browser, but it's actually the smallest and least interesting.

::fig /diagrams/what-is-a-browser/arch.png | The layers of a browser: UI, browser engine, rendering, JavaScript, networking and storage. | 
::fig /diagrams/what-is-a-browser/engines.png | The three engine families and the browsers that use them. | 
::fig /diagrams/what-is-a-browser/journey.png | The chain from the Enter key to pixels. | 

- The **browser engine** coordinates between the interface and the rendering engine, handling things like navigation and history.

- The **rendering engine** takes HTML, CSS and images and turns them into pixels. The main ones today are Blink in Chrome, Edge and Opera, WebKit in Safari, and Gecko in Firefox.

- The **JavaScript engine** parses and runs scripts. V8 powers Chrome, JavaScriptCore powers Safari, and SpiderMonkey powers Firefox. We saw how these use JIT compilation in the chapter on compilers.

- The **networking layer** fetches resources over HTTP, handles caching, cookies and TLS.

- The **storage layer** handles cookies, local storage, IndexedDB and the cache.

If you remember how a game engine has separate systems for graphics, physics and audio, it's the same idea. The difference is that a game engine runs code its authors wrote, and a browser has to run code from *anyone*, on pages it has never seen before, and keep the user safe while it does. That single requirement shapes nearly every design decision.

## Step one: finding the server

You type `example.com` and press enter. First the browser checks whether you meant to search or to navigate, and works out the full URL, adding `https://` if you didn't.

::fig /diagrams/what-is-a-browser/url.png | The parts of a URL. | 
::fig /diagrams/what-is-a-browser/cache.png | A request is answered from the cache when the copy is still fresh. | 

Before going to the network, it checks its own **cache**. If it has downloaded this resource recently, and the server said it was fine to reuse, the browser can skip the request entirely. This is the cheapest and fastest request you can make: the one you don't.

If not, it needs to find the server. We covered how in the chapter on how the internet works: the browser asks DNS for the IP address of `example.com`, opens a TCP connection, and then runs a TLS handshake to set up encryption. Modern browsers do all of this as early as they can, and may start looking up addresses and opening connections while you're still typing the URL, based on a guess about where you're heading.

Then it sends an HTTP request:

::fig /diagrams/what-is-a-browser/conn.png | DNS, TCP, TLS and HTTP in order between browser and server. | 

```
GET / HTTP/2
Host: example.com
Accept: text/html
Accept-Encoding: gzip, br
Cookie: session=abc123
```

The server replies with a status line, some headers and a body, and that body starts, in the simplest case, with something like `<!DOCTYPE html>`. The browser doesn't wait for the whole file to arrive. It starts working on the first bytes right away, because every millisecond counts, and **streaming** lets it get ahead.

::fig /diagrams/what-is-a-browser/http.png | A request and a response side by side. | 

## Building the DOM

The first job is to make sense of the HTML. As the bytes arrive, the browser decodes them into characters, using the encoding named in the headers, and then it **tokenises** them into tags and text, much like the lexer in a compiler.

::fig /diagrams/what-is-a-browser/htmlpipe.png | From bytes to characters, tokens, nodes and the DOM. | 
::fig /diagrams/what-is-a-browser/forgive.png | Broken HTML is repaired by the same rules in every browser. | 

Then comes the part that surprises many people. You might expect a parser to handle HTML in the same strict way that a compiler handles code, rejecting anything that's malformed. But HTML has *never* been strict. Early browsers accepted any mess, and there were so many pages that depended on that behaviour that it had to be preserved forever. So the HTML spec defines, in extraordinary detail, exactly what a parser must do with every kind of broken input: unclosed tags, misnested elements, a `<td>` outside a table. There's no such thing as an HTML syntax error, only a defined way to recover from it, and every browser follows the same algorithm to produce the same result.

The result is a tree called the **DOM**, the Document Object Model. Each element becomes a node, with children for the elements inside it.

::fig /diagrams/what-is-a-browser/dom.png | HTML source and the DOM tree built from it. | 

```
<html>
  <body>
    <h1>Hello</h1>
    <p>Some <em>text</em></p>
  </body>
</html>
```

becomes

It's the same idea as the syntax tree from the last chapter, and as soon as you see the page as a tree, the rest follows. The DOM is also the live structure that JavaScript works with: when a script calls `document.querySelector` or changes some text, it's reading and editing this tree. The HTML file is just the starting point.

While the parser works, it can find things that need to be fetched: a stylesheet in a `<link>`, an image, a script. It sends off requests for those as soon as it spots them, and a separate lightweight **preload scanner** runs ahead of the main parser, just looking for URLs to start downloading, so the network is never sitting idle.

::fig /diagrams/what-is-a-browser/preload.png | The preload scanner finds URLs ahead of the main parser. | 

### Scripts block the parser

There's a catch with scripts. A plain `<script>` tag can call `document.write`, which inserts text into the very stream the parser is reading, or it can change the DOM in ways the parser needs to know about. So when the parser hits a script, it has to stop, wait for the script to download, run it, and only then go on. A slow script can freeze everything below it.

This is why the `defer` and `async` attributes exist. A `defer` script downloads in parallel and runs after the document is parsed. An `async` script runs as soon as it arrives, whenever that is. And it's why people say to put scripts at the end of the body, and why a page with five big scripts in the head can feel so slow.

::fig /diagrams/what-is-a-browser/scripts.png | Timelines of plain, deferred and async scripts. | 

## CSS and the CSSOM

While the DOM is being built, the browser is also parsing CSS. Style rules are turned into another tree, the **CSSOM**, which is a structured version of all the rules the page can apply.

Parsing CSS is simpler than HTML, but *applying* it is where the work lies. For every element in the DOM, the browser has to work out the final value of every CSS property, which is known as the **computed style**. A single element could be matched by dozens of rules, from the browser's default stylesheet, the page's stylesheets and inline styles, and it needs to decide which wins.

The decision is made by the **cascade**, the C in CSS. Rules are sorted by importance, then **specificity**, then by the order in which they appear. Specificity counts how precisely a selector targets an element: an `#id` beats a `.class`, which beats a bare tag name. Then, for properties that aren't set at all, **inheritance** passes values down from parent to child, so setting a font on the `body` carries all the way down the tree, while setting a border on it doesn't.

::fig /diagrams/what-is-a-browser/cascade.png | Rules from several sources sorted into one computed style. | 
::fig /diagrams/what-is-a-browser/spec.png | Selector specificity from tag to inline style. | 

You can see how much work that is. A page might have thousands of elements and thousands of rules, and the browser has to match every selector against every element. Selectors are matched from right to left, so for `.nav a`, it first finds every `a` and then checks whether it has a `.nav` ancestor. That's much faster than the other direction, since most elements fail on the first test.

::fig /diagrams/what-is-a-browser/selector.png | The selector .nav a matched from the right. | 

Unlike HTML, CSS is **render-blocking**. The browser won't paint anything until it's finished loading the stylesheets, because otherwise it would show the unstyled page for a moment, and then jump. That's why a flash of unstyled content is rare today, and why the CSS in your page's head matters so much for how quickly it appears.

::fig /diagrams/what-is-a-browser/cssblock.png | First paint waits for CSS but not for all of the HTML. | 

## The render tree

Now that we have the DOM and the computed styles, the browser combines them into a **render tree**, which contains only the things that are actually going to be drawn. An element with `display: none` is in the DOM, but not in the render tree, since it takes up no space at all. The `<head>` isn't there either. Each node that does make it in carries its computed style with it.

This is also where **pseudo-elements** like `::before` and `::after` are created: they have no node in the DOM, but each gets a node in the render tree.

::fig /diagrams/what-is-a-browser/rendertree.png | The DOM and the render tree that leaves out hidden nodes. | 

## Layout

The render tree says *what* to draw, but not *where*. That's the job of **layout**, sometimes called reflow, which works out the exact position and size of every box on the page.

The model is, at its core, boxes inside boxes. Every element generates a rectangle with a content area, surrounded by padding, then a border, and then a margin.

::fig /diagrams/what-is-a-browser/boxmodel.png | Content, padding, border and margin as nested rectangles. | 

Layout works from the top of the tree to the bottom, and then back up again. Parents tell their children how much width they have available, the children work out how tall they need to be given that width, and report back, and the parent uses that to place the next child. Text is the most expensive part: to know how tall a paragraph is, the browser has to run text shaping for every word, using the process from the chapter on how to make a font, and then break lines wherever they hit the edge of the container.

::fig /diagrams/what-is-a-browser/layoutflow.png | Width is passed down and height is reported up. | 

The simple flow of boxes is only the beginning. Modern CSS has more elaborate layout systems, and each is a miniature algorithm in its own right. **Flexbox** distributes space along one axis, growing and shrinking items according to their flex factors. **Grid** lays out items in two dimensions, with tracks sized by constraints that have to be resolved against each other. **Floats**, **positioned** elements and **tables** all have their own rules. Some of these are surprisingly hard: working out the width of a table column may need the browser to measure the content of every cell twice.

::fig /diagrams/what-is-a-browser/flexgrid.png | Flexbox along one axis and grid in two. | 

Layout is also where a major cost hides. Because everything depends on everything else, changing one element can ripple through the page. Make an image taller, and everything below it moves down. If JavaScript reads a layout value, like `element.offsetHeight`, right after changing a style, the browser has to run layout *immediately* to give a correct answer, a trap known as **layout thrashing**. A loop that alternates between writing styles and reading sizes can force a full layout on every iteration, and turn a page that should take milliseconds into one that crawls.

::fig /diagrams/what-is-a-browser/reflow.png | One taller image pushes every box below it down. | 
::fig /diagrams/what-is-a-browser/thrash.png | Reading a layout value right after a style change forces layout at once. | 

## Paint

Layout gives us rectangles, and painting turns them into something visible. The browser walks the tree and produces a list of **paint records**: draw this rectangle in this colour, draw this text at these coordinates, draw this image, clip to this rounded corner.

::fig /diagrams/what-is-a-browser/paint.png | A display list of drawing instructions. | 
::fig /diagrams/what-is-a-browser/stacking.png | Paint order from backgrounds to higher z-index. | 

The order is important, and it follows the rules of **stacking contexts**. Backgrounds go down first, then borders, then the content, and then anything with a higher `z-index` is placed above. It's the painter's algorithm that we met when talking about the z-buffer: the things at the back are drawn first, and the things in front cover them up.

At this stage, nothing's been drawn on the screen. The output is a recipe, a display list, describing what to draw. The actual pixels are produced by the next step, which is where the browser's graphics stack takes over.

## Raster and compositing

Here it all connects to the chapters you've already read. The display list is handed to a graphics library, Skia in Chrome and Core Graphics in Safari, which **rasterises** it using the techniques from the chapter on rasterisation and anti-aliasing: filling shapes, anti-aliasing the edges, and drawing text from the font outlines. Increasingly, this work is done on the GPU, which is very good at filling shapes, in parallel.

::fig /diagrams/what-is-a-browser/raster.png | The display list becomes pixels through a graphics library. | 

But a clever optimisation makes modern browsers fast to scroll and animate. Instead of painting the whole page into one big picture, the browser splits it into separate **layers**, and rasterises each one into a texture, usually broken into smaller square **tiles** so that only the visible parts need to be drawn. Anything that might move independently, like a fixed header, a scrolling container, or an element with a CSS animation, tends to get its own layer.

::fig /diagrams/what-is-a-browser/layers.png | A page split into layers and tiles. | 

A final step called **compositing** then stacks these layers on top of each other, with their positions, transforms and opacity, to make the final image. And this is the key: compositing is cheap, so when you scroll, the browser doesn't have to re-run layout or paint. It just slides the existing textures around, on the GPU, usually in a separate thread from the one running your JavaScript. That's why scrolling can stay smooth even when a page's scripts are busy.

::fig /diagrams/what-is-a-browser/composite.png | Layers stacked by the GPU compositor into the final image. | 

This also explains one of the most common pieces of performance advice on the web: animate `transform` and `opacity`, and not `top` or `width`. Changing `transform` only affects how the layers are composited, which the GPU can do at 60 or 120 frames per second without bothering the main thread. Changing `width` forces layout, then paint, then raster, every single frame.

::fig /diagrams/what-is-a-browser/costtable.png | Which pipeline stages each kind of CSS change forces. | 

## JavaScript and the event loop

Everything we've looked at so far could produce a static page, but the web is interactive, and this is where JavaScript comes in. Scripts can read and change the DOM, listen for events, fetch more data and draw on a canvas.

A browser tab has one **main thread**, and it does an enormous amount: parsing HTML, running scripts, calculating styles, performing layout and painting, and handling clicks and keystrokes. JavaScript is single-threaded, so only one thing at a time can run, and the rest wait their turn. This is managed by the **event loop**, which is a delightfully simple idea. There's a queue of tasks: a click, a timer firing, a network response arriving. The loop picks up the first task, runs it to completion, then runs any pending rendering work, and then goes back for the next task.

::fig /diagrams/what-is-a-browser/eventloop.png | The event loop cycle of task, microtasks and render. | 

```
while (true) {
    task = queue.nextTask()
    run(task)
    runMicrotasks()
    if (timeToRender) { styles(); layout(); paint() }
}
```

The consequence is that a long-running script blocks everything. If your code spends 200 milliseconds in a loop, no click can be handled, no animation advances, and no rendering happens for 200 milliseconds, and the page is frozen. A good rule of thumb is that a task shouldn't take more than 50 milliseconds, to leave time to respond to the user. This is why browsers have asynchronous APIs everywhere: `fetch` doesn't block while the network request is in flight, it returns a promise and the response is added to the queue when it arrives. Work that really does take a long time can be moved to a **Web Worker**, a separate thread with its own event loop, which can talk to the page only by passing messages.

::fig /diagrams/what-is-a-browser/longtask.png | A long task blocks clicks and animation. | 

Displays refresh at a fixed rate, typically 60 times a second, so the browser has about 16 milliseconds per frame to do everything: run scripts, work out styles, layout, paint and composite. If it takes longer, the frame is missed, and you see **jank**. Animation code uses `requestAnimationFrame`, which asks the browser to call the function just before the next frame is painted, so that the work is lined up with the screen's refresh and not scattered at random.

::fig /diagrams/what-is-a-browser/frame.png | The 16 millisecond frame budget split between stages. | 

## Security

Now let's come back to that point from the start: a browser downloads and runs code from strangers, hundreds of times a day. Every tab you open is running someone's program on your computer. Making that safe is arguably the browser's most important job, and a lot of its architecture exists for this reason.

The foundation is the **same-origin policy**. An *origin* is the combination of a scheme, host and port, like `https://example.com:443`. A page can freely load images, styles and scripts from anywhere, but it can't *read* data from a different origin. A script on `evil.com` can't read your emails from `mail.example.com`, even though your browser has your cookies for it. Without this rule, the web as we know it couldn't exist. When a legitimate site does need to share data across origins, it can opt in with explicit headers, a mechanism known as **CORS**.

::fig /diagrams/what-is-a-browser/origin.png | What a page may and may not do across origins. | 

Then there's the matter of what happens if the rules are broken. Browsers are huge programs, written largely in C++, and they've had their share of memory bugs. So modern browsers use a **multi-process architecture**. Chrome runs each site in its own process, called **site isolation**, and those processes run in a **sandbox**, a tightly restricted environment that can't touch your files or most system calls. If a malicious page finds a bug in the renderer, it takes over a process that can do almost nothing, and it still has to escape the sandbox to do any harm. A separate privileged *browser process* handles the things that need real access, like the network and the file system, and the renderers have to ask it politely.

::fig /diagrams/what-is-a-browser/isolation.png | Tabs in separate sandboxed processes. | 

The discovery of the Spectre vulnerability in 2018 showed how deep this goes. A processor's speculative execution, which we met in the chapter on how a GPU works, could be tricked into leaking data across boundaries, using nothing but a high-precision timer in JavaScript. Browsers responded by reducing the precision of their timers, and by tightening isolation between sites so that data from other origins wasn't even in the same process to be read.

::fig /diagrams/what-is-a-browser/spectre.png | The Spectre chain from speculation to a timing leak. | 

And all of this builds on the foundation of encryption we saw in the chapter on cryptography: certificates to check that you're talking to the real server, and HTTPS to stop anyone in between from reading or changing the page. A browser tells you when something's wrong with that, and makes it hard to ignore.

::fig /diagrams/what-is-a-browser/https.png | HTTPS between you and the server. | 

## Why browsers are so complicated

It's easy to see why the browser is so big. It's an HTML parser, a CSS engine, a layout engine, a graphics library, a font renderer, a JavaScript virtual machine with a multi-tier JIT, a network stack, a media player, a cryptography library, a database, a sandbox and a security model, all wrapped in a user interface. It implements thousands of pages of specifications and is expected to handle every page ever written for the web, including the badly written ones from 1996. The Chromium codebase has tens of millions of lines of code.

::fig /diagrams/what-is-a-browser/everything.png | The many components a browser contains. | 

And it has to do all that quickly. A page should start to appear within a second, respond to a tap within a tenth of one, and scroll at the refresh rate of your screen, on a phone, over a bad connection, with ads, trackers and a hundred scripts all running at the same time.

That's why the browser is the most complex piece of software you use every day, and an extraordinary example of what a single, shared standard can enable. A page written once can run on a phone, a laptop, a television or a car dashboard, and the web works because every browser follows the same set of rules for turning text into pixels. In the end, that's all a browser is: a very careful, very fast, very paranoid machine for turning a stream of text into something you can see and touch.
