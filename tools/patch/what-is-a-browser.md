@@ - The **user interface** is everything
::dg arch | The layers of a browser: UI, browser engine, rendering, JavaScript, networking and storage. | 
::dg engines | The three engine families and the browsers that use them. | 
::dg journey | The chain from the Enter key to pixels. | 

@@ You type `example.com` and press enter.
::dg url | The parts of a URL. | 
::dg cache | A request is answered from the cache when the copy is still fresh. | 

@@ Then it sends an HTTP request:
::dg conn | DNS, TCP, TLS and HTTP in order between browser and server. | 

@@ because every millisecond counts, and **streaming** lets it get ahead.
::dg http | A request and a response side by side. | 

@@ much like the lexer in a compiler.
::dg htmlpipe | From bytes to characters, tokens, nodes and the DOM. | 
::dg forgive | Broken HTML is repaired by the same rules in every browser. | 

@@ The result is a tree called the **DOM**
::dg dom | HTML source and the DOM tree built from it. | 

@@ a separate lightweight **preload scanner**
::dg preload | The preload scanner finds URLs ahead of the main parser. | 

@@ This is why the `defer` and `async` attributes exist.
::dg scripts | Timelines of plain, deferred and async scripts. | 

@@ The decision is made by the **cascade**
::dg cascade | Rules from several sources sorted into one computed style. | 
::dg spec | Selector specificity from tag to inline style. | 

@@ Selectors are matched from right to left
::dg selector | The selector .nav a matched from the right. | 

@@ Unlike HTML, CSS is **render-blocking**.
::dg cssblock | First paint waits for CSS but not for all of the HTML. | 

@@ This is also where **pseudo-elements**
::dg rendertree | The DOM and the render tree that leaves out hidden nodes. | 

@@ Every element generates a rectangle with a content area
::dg boxmodel | Content, padding, border and margin as nested rectangles. | 

@@ Layout works from the top of the tree to the bottom
::dg layoutflow | Width is passed down and height is reported up. | 

@@ **Flexbox** distributes space along one axis
::dg flexgrid | Flexbox along one axis and grid in two. | 

@@ Layout is also where a major cost hides.
::dg reflow | One taller image pushes every box below it down. | 
::dg thrash | Reading a layout value right after a style change forces layout at once. | 

@@ The browser walks the tree and produces a list of **paint records**
::dg paint | A display list of drawing instructions. | 
::dg stacking | Paint order from backgrounds to higher z-index. | 

@@ Here it all connects to the chapters you've already read.
::dg raster | The display list becomes pixels through a graphics library. | 

@@ But a clever optimisation makes modern browsers fast to scroll and animate.
::dg layers | A page split into layers and tiles. | 

@@ A final step called **compositing**
::dg composite | Layers stacked by the GPU compositor into the final image. | 

@@ This also explains one of the most common pieces of performance advice on the web
::dg costtable | Which pipeline stages each kind of CSS change forces. | 

@@ This is managed by the **event loop**
::dg eventloop | The event loop cycle of task, microtasks and render. | 

@@ The consequence is that a long-running script blocks everything.
::dg longtask | A long task blocks clicks and animation. | 

@@ Displays refresh at a fixed rate
::dg frame | The 16 millisecond frame budget split between stages. | 

@@ The foundation is the **same-origin policy**.
::dg origin | What a page may and may not do across origins. | 

@@ So modern browsers use a **multi-process architecture**.
::dg isolation | Tabs in separate sandboxed processes. | 

@@ The discovery of the Spectre vulnerability in 2018
::dg spectre | The Spectre chain from speculation to a timing leak. | 

@@ And all of this builds on the foundation of encryption
::dg https | HTTPS between you and the server. | 

@@ It's easy to see why the browser is so big.
::dg everything | The many components a browser contains. | 
