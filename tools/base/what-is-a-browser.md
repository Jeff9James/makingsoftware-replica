<!-- chunk 1831.84c922196771ac4e.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /networking-and-the-web/what-is-a-browser/hero.png | The rendering engine architecture of a web browser. | 2400x952

I feel pretty confident in saying that the browser you are using to read this article is the most complex piece of software you use on a daily basis. It is essentially an entire operating system running inside another operating system.

At it's core, a browser is an engine for parsing HTML, CSS and JavaScript, and rendering web pages according to a set of standards. That would be complex enough on its own, but they also have to handle networking, security, caching, executing JavaScript - and they need to do all of this super, super fast.

The architecture diagram is from a specification written in 1995, and the fact that it still describes the shape of a modern browser is either a testament to the design or a sign of how little the problem has changed. Both are true, and the parts that moved are the ones nobody had thought about, such as the graphics pipeline and the process model.

The layering is also a description of who can break what. A bug in the networking layer shows up as a slow page, a bug in the renderer shows up as a wrong page, and a bug in the sandbox shows up as a security incident. The layers are a map of the consequences as much as a map of the code.

::fig /diagrams/what-is-a-browser/arch.png | The layers of a browser: UI, browser engine, rendering, JavaScript, networking and storage.

The layers in that picture are the ones the standard architecture names, and every browser you have used is an arrangement of them. The user interface draws the tabs and the address bar, the browser engine decides what to ask the renderer for, and the renderer turns documents into pixels. The networking stack fetches, the storage layer remembers, and the JavaScript engine runs the code. The engine families also explain why a browser on iOS cannot ship its own engine. Every browser on that platform uses WebKit, because the rules of the store require it. A rendering difference that only appears on iOS is therefore not a difference between Chrome and Safari, but a difference between two platforms' versions of the same engine.

::fig /diagrams/what-is-a-browser/engines.png | The three engine families and the browsers that use them.

Three engines cover almost everything you will meet. Blink runs in Chrome, Edge and Opera, WebKit runs in Safari and in every browser on iOS, and Gecko runs in Firefox. The standards exist so that a page can be written once and behave the same in all three. The differences that survive are the field's permanent argument, and they are usually about something nobody specified.

## From a URL to a request

Everything starts with a string. You type an address and the browser parses it into a scheme, a host, a port, a path and a query, which is a small piece of grammar that people rarely think about and every page depends on. A URL also carries a fragment, the part after the hash, which is never sent to the server. The browser keeps it and the page's own script reads it, which is how a single page application shows different content at different addresses without a round trip. It is the one part of an address that belongs entirely to the client. The port is the part almost nobody types and every connection needs. A scheme has a default port, eighty for http and four hundred and forty-three for https, and the browser supplies it when the address does not. That is why a server listening on the wrong port is unreachable from an address that looks correct.

::fig /diagrams/what-is-a-browser/url.png | The parts of a URL.

The scheme decides what happens next. An http or https address goes to the networking stack, a file address reads from disk, and a mailto address hands off to another program entirely. That decision is made before any network traffic exists, which is why a typo in the scheme produces an error before anything is fetched. The chain is also a useful debugging map, because a failure at each step looks different. Nothing at all means DNS or the connection, and a blank page with a spinner means the response never finished. A page of unstyled text means the stylesheet failed, and a page that looks right but does not respond means the script failed. Reading the symptom backwards through the chain is most of the diagnosis.

::fig /diagrams/what-is-a-browser/journey.png | The chain from the Enter key to pixels.

The journey in that figure is the shape of the whole chapter. A name becomes an address, an address becomes a connection, a connection carries a request, a response carries bytes, the bytes become a tree, the tree becomes boxes, the boxes become pixels, and the pixels appear on a screen. Each of those arrows is a subsystem with its own rules.

The first arrow is DNS, which turns a hostname into an address. The browser asks a resolver, the resolver asks a root server, a top level domain server and an authoritative server in turn, and the answer is cached at every step. That is why the first visit to a site is slower than the second, and why a DNS change can take a day to reach everyone. The round trips add up quickly, which is why modern protocols attack the count rather than the bytes. A request over a new connection costs three round trips before anything is sent, and a resumed connection costs one. A server on the other side of the world adds about a hundred milliseconds per trip. The newer protocols attack the handshakes by combining them. HTTP over a newer transport can carry several requests over one connection, and a version that runs over the same transport as video can open a connection in a single round trip. Each of those changes removes a step from the chain in the figure.

::fig /diagrams/what-is-a-browser/conn.png | DNS, TCP, TLS and HTTP in order between browser and server.

The connection comes next, and it is three handshakes in a row. DNS resolves the name, TCP opens a connection, and TLS negotiates encryption and proves the server's identity. Only then does the first byte of the request travel. A cold connection therefore costs several round trips before anything useful happens. HTTP/3 folds the transport and encryption handshakes together over UDP, and connection reuse skips all of them on a second request to the same host. That is most of why a warm page load feels so much faster than the first one.

::fig /diagrams/what-is-a-browser/https.png | HTTPS between you and the server.

TLS is worth understanding because it is the part of the browser that is most often misunderstood. The certificate proves that the server you reached is the one named in the address, and the encryption stops anyone between you and it reading the traffic. It proves nothing about whether the site is honest, which is why a padlock appears on a phishing page as readily as on a bank.

The status code is the part of the response that programs read and people ignore. A two hundred means success, a three hundred means look elsewhere, a four hundred means the request was wrong, and a five hundred means the server was. Almost every confusing failure in a web application is one of those numbers read as a different one.

The headers are the part of the protocol that grew without a plan. A request can carry dozens of them, most of them added by a framework rather than by a person, and the size of a header block can exceed the content it describes. Compression of headers was added to the second version of the protocol for exactly that reason.

::fig /diagrams/what-is-a-browser/http.png | A request and a response side by side.

The request itself is a small block of text: a method, a path, a set of headers and sometimes a body. The response is the same shape with a status code and the content. Almost everything the modern web does, from authentication to streaming video, is a variation on those two blocks of text. The validator is usually an entity tag or a last modified date, and the browser sends it back as a conditional header. A server that answers with a not modified status sends no body, which turns a megabyte of image into a few hundred bytes of headers. That mechanism is why a second visit feels instant.

The cache is also shared between tabs and backed by disk, which is why clearing it is the first thing anyone tries when a site behaves strangely. A stale copy can outlive a deploy by minutes or by days depending on the headers, and the difference between a cache control header and an expires header is the difference between two different ways of saying the same thing.

::fig /diagrams/what-is-a-browser/cache.png | A request is answered from the cache when the copy is still fresh.

Caching is the first place the browser saves you from the network. A response can carry a lifetime and a validator, and while the copy is fresh the browser answers from disk without asking anyone. When it expires the browser asks a conditional question, and a server that says nothing has changed costs a few hundred bytes rather than a megabyte.

## From bytes to a tree

The response body arrives as bytes, and the parser's first job is to decide what they mean. A declared encoding turns bytes into characters, the tokeniser turns characters into tags and text, and the tree builder turns tokens into nodes. The result is the document object model, which is the browser's own representation of your page. The byte to character step is where an encoding bug shows up, and it shows up as mojibake rather than as an error. A page served without an encoding declaration is guessed at, and the guess is usually right and occasionally spectacular. That is why the declaration belongs in the first bytes of the document rather than anywhere convenient.

::fig /diagrams/what-is-a-browser/htmlpipe.png | From bytes to characters, tokens, nodes and the DOM.

The DOM is also live, which is the difference between it and the file. A script that changes an attribute changes the tree, and every later query sees the change. That is why the order of scripts matters, and why a query for an element that a later script creates returns nothing at all. A parser that has to stop and wait for a script in the head is blocking, and a deferred script runs after the document is parsed. That is the difference between a page that paints and a page that sits blank.

::fig /diagrams/what-is-a-browser/dom.png | HTML source and the DOM tree built from it.

The DOM is a tree of nodes rather than a copy of the file, and the difference matters. The parser closes tags you left open, moves elements that are not allowed where you put them, and inserts the head and body that you did not write. What you inspect in the developer tools is the browser's correction of your document rather than the document itself. The repair rules are why a table tag outside a table still works and why a paragraph inside a paragraph is closed early. The parser has a stack of open elements and a table of what to do when it sees each tag, and the table is long enough to fill a specification chapter. None of it is guesswork.

::fig /diagrams/what-is-a-browser/forgive.png | Broken HTML is repaired by the same rules in every browser.

The forgiveness is a specification rather than a courtesy. Every browser repairs the same broken markup in the same way, because the rules for doing it are written down in the same detail as the rules for valid markup. That is why a page from 1998 still renders, and why the web never had a strict mode that broke the old pages. The scanner is a second, simpler parser that looks only for things worth fetching. It does not build a tree and it does not run anything, so it can race ahead of the real parser and start the requests early. That is why a page with a blocking script in the head still fetches its images in parallel.

::fig /diagrams/what-is-a-browser/preload.png | The preload scanner finds URLs ahead of the main parser.

Parsing is blocked by scripts, which is why the browser runs a second scanner ahead of the first. While the main parser waits for a script to download and execute, the preload scanner reads ahead for images, stylesheets and other scripts and starts fetching them. That single optimisation is a large part of why modern pages feel fast. The practical rule that comes out of those timelines is to defer almost everything. A deferred script runs after the document is parsed and before the document finishes loading, in the order it appeared, which is what almost every page wants. An async script is for something independent that nothing waits for.

The timeline also explains why a script in the body used to be the advice. Before the attributes existed, putting a script at the end of the document was the only way to stop it blocking the parser, and that advice survived long after the attributes made it unnecessary. A great deal of web folklore is a workaround for a constraint that no longer exists.

::fig /diagrams/what-is-a-browser/scripts.png | Timelines of plain, deferred and async scripts.

The attributes on a script tag decide when it runs, and the difference is visible in the timeline. A plain script stops parsing until it has run, a deferred script waits until the document is parsed and then runs in order, and an async script runs as soon as it arrives. Choosing between them is choosing what the browser is allowed to do while it waits.

## From styles to pixels

A tree of nodes has no appearance at all, so the next stage is to decide what each node should look like. The rules come from several places, and the browser sorts them into one computed style per element by a procedure called the cascade. The cascade also has to handle inheritance, which is a separate mechanism with a confusingly similar name. Some properties inherit from parent to child and some do not, and the computed value of an inherited property is whatever the parent computed. That is why a font size set on the body reaches every element that does not set its own.

::fig /diagrams/what-is-a-browser/cascade.png | Rules from several sources sorted into one computed style.

The order of the cascade is the thing to know. Origin and importance come first, then specificity, then document order. That is why a style attribute beats a stylesheet rule and why an important declaration beats both, and it is why a rule you wrote later does not always win. The modern fix for the specificity problem is a layer, which lets a stylesheet declare that its rules sit below another set regardless of how specific they are. It is the first addition to the cascade in twenty years that changes what large teams can do, because it makes the order of a stylesheet explicit rather than emergent.

::fig /diagrams/what-is-a-browser/spec.png | Selector specificity from tag to inline style.

Specificity is a score with three parts, one for identifiers, one for classes and attributes, and one for element names. It is compared like a number with three digits, so a single identifier beats any number of classes. That comparison is the source of most of the frustration in large stylesheets, and the reason a codebase eventually bans identifiers in selectors. A selector engine can also be asked to match from script, and the same right to left rule applies. A query for a class is fast because the browser keeps an index of which elements have which classes, and a query for a deep descendant chain is slower because it has to walk upwards for each candidate.

::fig /diagrams/what-is-a-browser/selector.png | The selector .nav a matched from the right.

Matching runs from the right of the selector to the left, because the rightmost part is the most selective. The browser finds every anchor first and then checks whether each one has an ancestor with the right class, which is why a selector ending in an element name is fast and one ending in a universal selector is not. The blocking is a trade the browser makes on your behalf, and it is the reason a page can be blank for a second and then appear all at once. The browser could paint earlier with no styles and then repaint, and it decided that a flash of unstyled content is worse than a moment of nothing. Every framework that fights that decision ends up reinventing it.

::fig /diagrams/what-is-a-browser/cssblock.png | First paint waits for CSS but not for all of the HTML.

CSS is render blocking, which surprises people who expect only scripts to be. A stylesheet in the head has to arrive before the first paint, because painting with the wrong styles and then repainting would be worse than waiting. That is why a slow stylesheet makes a page feel slower than a slow image. The computed styles are then combined with the tree to produce a render tree, which holds one entry per visible element with everything it needs to be drawn. Nodes that produce no box are left out, which is why a hidden element takes no space and why a display none subtree costs nothing to paint. The render tree also carries the computed style of each node, so the layout stage never has to look back at the cascade. That separation is why changing a class and reading a computed style are different operations with different costs, and why the style recalculation appears as its own row in a performance profile.

The render tree is also why some elements cannot be styled the way people expect. A table row without a table, or a list item without a list, produces a box with no parent to lay it out, and the browser either inserts the missing element or ignores the styling. The tree is the truth and the markup is a suggestion.

::fig /diagrams/what-is-a-browser/rendertree.png | The DOM and the render tree that leaves out hidden nodes.

Margins have a behaviour that surprises everyone once. Two vertical margins next to each other collapse into the larger of the two rather than adding, which is why a heading and a paragraph can end up closer together than the sum of their margins suggests. Horizontal margins do not collapse, and the asymmetry has no better justification than history. The box sizing property is the one line of CSS that changes the whole model. With the default, a width is the content width and the padding adds to it, so a box with a hundred pixel width and ten pixel padding is a hundred and twenty wide. With the border box value, the width includes them, which is what most people mean and why every reset stylesheet sets it.

::fig /diagrams/what-is-a-browser/boxmodel.png | Content, padding, border and margin as nested rectangles.

Every visible element becomes a box with four nested regions, and the box model decides how those regions combine. Content, padding, border and margin in that order from the inside out, with the box sizing property deciding whether the width you set includes the padding and the border. Getting that property wrong is the classic cause of a layout that is a few pixels wider than its container.

The single pass is why layout is fast in the common case and why some layouts are not. A float or a table can force the browser to look at content it has already placed, and a layout that depends on the height of its own content forces a second pass. Most of the art of CSS performance is staying inside one pass. The one pass is also why an element that depends on its own content for its width cannot also influence its parent's width. That circularity is why a percentage width inside a shrink to fit container resolves to zero, and why the fix is almost always to give the container an explicit size or a different display value.

::fig /diagrams/what-is-a-browser/layoutflow.png | Width is passed down and height is reported up.

Layout is where the boxes get positions, and the normal flow algorithm is one pass in each direction. A parent tells each child how wide it may be, and each child reports back how tall it turned out. That single rule explains why a percentage height does not work without a height on the parent, and why intrinsic sizing is so hard to reason about. Grid also made a class of layout possible that used to need a framework. Centring a box in two directions is three lines of CSS now and was a stack of hacks for a decade, and the hacks are still in old stylesheets because removing them risks changing something nobody looked at.

::fig /diagrams/what-is-a-browser/flexgrid.png | Flexbox along one axis and grid in two.

Flexbox and grid are two more layout algorithms with the same interface. Flex distributes space along one axis and grid places items in two, and both are specified in enough detail that every browser produces the same answer. The days of a layout working in one browser and collapsing in another ended when those specifications were implemented properly. The fix has a name, and it is the single most effective thing a page can do for its own perceived speed. Declaring the width and height of every image and reserving space for every advertisement keeps the layout stable, and a page that does not jump while it loads feels faster than a page that does, even when it is not.

::fig /diagrams/what-is-a-browser/reflow.png | One taller image pushes every box below it down.

Layout is also the most expensive stage to repeat, because a change in one place can move everything after it. An image that loads without a declared size pushes the text below it down the page, and the browser has to lay out that part of the document again. That is the whole reason for reserving space with width and height attributes.

The pattern shows up in real code as a loop that reads an element's height, changes something, and reads again. Each iteration pays for a full layout, and a list of a hundred items pays a hundred times. Moving the reads before the writes turns the same code into one layout, and the speedup is often a factor of ten.

::fig /diagrams/what-is-a-browser/thrash.png | Reading a layout value right after a style change forces layout at once.

The worst version of that cost is layout thrashing, where code alternates between writing a style and reading a measurement. Each read forces the browser to lay out immediately so it can answer, and each write invalidates the layout it just computed. The fix is to do all the reads first and all the writes afterwards, which is why every animation library batches them. The display list is ordered back to front, and the order is why a semi transparent element costs more than an opaque one. Overlapping transparent content has to be blended in the right order, and a browser cannot skip the parts that are covered unless it can prove nothing shows through. The list is also where text becomes something other than text. A run of characters is turned into glyphs with positions and handed to the rasteriser, and after that point nothing in the pipeline knows what the words said. That is why selecting text is a separate mechanism from drawing it.

::fig /diagrams/what-is-a-browser/paint.png | A display list of drawing instructions.

Painting turns the laid out boxes into a display list, a sequence of drawing instructions in the order they must be applied. Nothing is rasterised yet, which is why the display list can be recorded once and replayed many times, and why a scroll of a static page is nearly free. The stacking context is the concept that makes z-index behave. An element with a position and a z-index creates one, and everything inside it is stacked relative to that context rather than to the page. A child with a z-index of a thousand cannot escape a parent with a z-index of one.

::fig /diagrams/what-is-a-browser/stacking.png | Paint order from backgrounds to higher z-index.

The order of that list is decided by the stacking rules, which are more complicated than a single z-index number. Backgrounds come first, then floats, then inline content, then positioned elements in the order their z-index puts them. A z-index that does not seem to work is almost always an element trapped inside a stacking context created by something above it. Rasterisation is done in tiles so that a small change does not require redrawing the whole page. A tile that has not changed is kept as a texture, and only the tiles the change touched are redrawn. That is why scrolling a long page is cheap once it has been drawn once.

::fig /diagrams/what-is-a-browser/raster.png | The display list becomes pixels through a graphics library.

Rasterisation is the step that produces actual pixels, and it is done on the graphics card through a library rather than by the browser itself. The display list is split into tiles, each tile is rasterised once, and a tile that has not changed is reused rather than redrawn. Layers are promoted for reasons the page does not always control. A transform that could be animated, a video, a canvas and an element with a will change hint all get their own layer, and too many layers cost memory and time to composite. That is why promoting everything is as bad as promoting nothing.

::fig /diagrams/what-is-a-browser/layers.png | A page split into layers and tiles.

The compositor runs on its own thread, which is why a scroll or a transform animation keeps going while the main thread is busy. That is the one place a page can stay smooth during a long task, and it is the reason animating a transform is the standard advice rather than a stylistic preference. The compositor is also where a fixed header keeps its position without any script. The element is promoted to its own layer, and the scroll is a change in where that layer is drawn rather than a relayout of the page. That is why a sticky header is cheap and a script that moves a header on scroll is not.

::fig /diagrams/what-is-a-browser/composite.png | Layers stacked by the GPU compositor into the final image.

The compositor is the last stage and the one that makes animation cheap. Layers are uploaded to the graphics card as textures, and moving one is a matter of changing where it is drawn rather than redrawing it. That is why a transform or an opacity animation can run at sixty frames a second while an animation of a layout property cannot. The table is also why a hover effect can be free and a hover effect can be expensive. Changing a colour repaints the element, changing a transform does not repaint at all, and changing a width relayouts the page. Two effects that look identical to a designer can differ by a factor of twenty in what they cost. The table also explains a piece of folklore that turns out to be true. Animating a box shadow is expensive, animating a transform is cheap, and the reason is not the visual complexity but which stages each one invalidates. The browser does not care how impressive the effect looks, only how much of the pipeline it has to redo.

::fig /diagrams/what-is-a-browser/costtable.png | Which pipeline stages each kind of CSS change forces.

The cost table is the most useful thing in this chapter for anyone who writes CSS. Changing a transform skips layout and paint entirely, changing a colour repaints but does not relayout, and changing a width does all three. Choosing which property to animate is choosing which row of that table your animation sits in, and the rows differ by a factor of twenty.

## The browser as an operating system

All of that work has to share one thread with your code, which is why the event loop is the thing every web developer eventually has to understand. The browser runs a task, then empties a queue of microtasks, then decides whether it is time to render, and then starts again. The loop is specified in enough detail that the order of a promise, a timeout and a render is the same in every browser. That is unusual for the web, and it exists because the alternative was a decade of pages that behaved differently in each engine. The specification is long and the rule it encodes is short.

The loop is single threaded by design, and the design was chosen for a reason. Two scripts changing the same page at the same moment would need locks, and locks in a browser would mean a page that can deadlock the tab. One thread with a queue is the alternative, and every awkward consequence of it follows from that choice.

::fig /diagrams/what-is-a-browser/eventloop.png | The event loop cycle of task, microtasks and render.

The order in that loop explains behaviour that looks arbitrary. A promise callback runs before the next task because microtasks are drained after each one, and a render happens between tasks rather than during them. That is why a loop that never yields freezes the page, and why a timeout of zero does not run immediately. The measurement tools name the problem for you now. A performance profile shows each task as a bar, marks the ones over fifty milliseconds, and shows the frames that were missed underneath. Reading that trace is a skill, and it is the skill that separates a page that is fast from a page that is believed to be fast.

::fig /diagrams/what-is-a-browser/longtask.png | A long task blocks clicks and animation.

A task that takes more than about fifty milliseconds is a long task, and it blocks everything behind it. The click that feels unresponsive and the animation that stutters are the same problem, which is why breaking work into chunks and yielding between them is the standard advice for a slow page. The budget is why the advice to keep a task under fifty milliseconds exists, and why that number is not the same as sixteen. A task can run for three frames worth of time and still leave the page responsive if it yields between them, because the browser gets to render in the gaps.

The budget also depends on the display, which is why a page can be smooth on one screen and stutter on another. A display that refreshes a hundred and twenty times a second gives eight milliseconds rather than sixteen, and a page that was tuned on a laptop can fail on a phone that refreshes faster. The number is a target rather than a constant.

::fig /diagrams/what-is-a-browser/frame.png | The 16 millisecond frame budget split between stages.

Sixty frames a second gives sixteen milliseconds for everything a frame needs. The browser's own work comes out of that budget before your code gets any of it. A page that drops frames is not necessarily doing something expensive, it may simply be asking for more than the budget allows at the moment a frame is due. The loop is also why the browser needs to be an operating system rather than a program. Each tab is a process, the graphics work is in another, and the network is in a third. A crash in a page therefore does not take the browser with it, and a slow page does not starve the others of memory. The process model has a cost that users feel as memory. Each tab carries its own copy of the engine, which is why a browser with thirty tabs uses several gigabytes. Site isolation made that worse on purpose, because the alternative was a bug in one page being able to read another.

::fig /diagrams/what-is-a-browser/isolation.png | Tabs in separate sandboxed processes.

Isolation is the security boundary, and it is enforced by the operating system rather than by the browser's own code. A page runs in a sandbox with no access to the file system and no ability to read another site's memory, and the process boundary is what makes that guarantee survive a bug in the renderer. The origin rule is why a request from one site to another is allowed to be sent and not allowed to be read. The server still receives it, which is why a cross site request can change state even when the response is opaque to the page that made it. That asymmetry is the source of a whole family of security bugs.

::fig /diagrams/what-is-a-browser/origin.png | What a page may and may not do across origins.

The origin is the unit that policy is written in: a scheme, a host and a port. Two pages on the same origin share storage and can read each other, and two pages on different origins cannot. That is why a script from another site cannot read your bank's page even though it runs in the same tab. The response to Spectre also cost performance, and that cost is still being paid. Timers were made less precise, some shared memory was turned off, and the boundary between processes became stricter. Every one of those changes made a page slightly slower in exchange for a guarantee that had been assumed rather than enforced.

::fig /diagrams/what-is-a-browser/spectre.png | The Spectre chain from speculation to a timing leak.

The origin model was almost broken by a class of attack published in 2018. Spectre used the processor's own speculative execution to leak memory across a boundary the software believed was airtight, and the fix was to put different sites in different processes and to blunt the timers an attacker needs. It is a browser guarantee that had to be rebuilt because the hardware underneath was not as strict as assumed. The components also explain why browser bugs are so hard to report usefully. A rendering difference can come from the parser, the cascade, the layout algorithm, the rasteriser or the compositor, and the only way to narrow it down is to disable parts of the pipeline and watch which change removes the problem. The component count is also why a browser ships on a schedule measured in weeks. A change to the parser can break a layout, a change to the compositor can break a video, and the test suite that catches those interactions is larger than most operating systems. The release trains exist because the interactions are the risk.

::fig /diagrams/what-is-a-browser/everything.png | The many components a browser contains.

The list of components in that figure is why the first sentence of this chapter is not an exaggeration. A browser contains a network stack, a parser for two languages, a layout engine, a graphics pipeline, a virtual machine, a sandbox, a storage system and a user interface. All of it has to work together within sixteen milliseconds to feel instant.

The thing worth taking away is that every visible property of a page comes from one of those stages. A slow first paint is a network or parser problem, a jump on load is a layout problem, a stutter on scroll is a paint or compositing problem, and a page that freezes on a click is the event loop. Knowing which stage you are in is most of the work of making a page fast.
