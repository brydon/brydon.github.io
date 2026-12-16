# Scene assets and reference artwork

The landing scene uses modeled 3D assets throughout. `js/cabin-models.mjs` builds Brydon and the resting dog and exposes the motorcycle and helmet models. `js/cabin-interior.mjs` builds the bookshelf, hearth, rug and furnishings. `js/cabin-scene.mjs` builds the cabin and landscape. Book lettering, equations and the tank badge are textures on model surfaces. The computer screen is real HTML.

Earlier generated pixel artwork guided the models: Brydon's glasses, brown hair and beard, green plaid, jeans and boots; the Iron's peanut tank, V-twin, mag wheels and twin chrome pipes; and the cabin's warm workshop atmosphere. Those images are not loaded as scene subjects.

The approved transparent rider and standing artwork remain outside the repository, in this task's visualization folder under `sprites/`. Their original foreground pixels were preserved by the explicitly approved local background-removal script. Generated source artwork also remains in the user's Codex generated-images folder.

`images/switchback/valley.png` is the earlier generated pixel valley, used only as a decorative header on the separate reading pages. It is not part of the 3D scene. The original portrait and research images remain with their reading content.

Three.js and CSS3DRenderer are pinned build dependencies; their license is copied into `js/vendor/THREE-LICENSE.txt`. No models or textures were extracted from the reference portfolio sites.

## Object close-ups

The porch helmet in `js/riding-helmet.mjs` uses the [Shoei Neotec 3](https://shoei-helmets.com/models/neotec-3/) as a reference for its modular shell, visor and vents. The dark visor and matte charcoal shell have different surface finishes. The helmet, ring and mug use their scene geometry for close-ups. The mug shows its current contents. The die rolls in a Three.js tray with procedurally drawn walnut and felt.

### Illustration prompts

These four cutouts were generated with the built-in ImageGen tool. The shared direction was to show one complete, tangible object from a stylized mountain cabin, with warm light, cool fill, a transparent background and no interface. The individual prompts are condensed below.

- [Fire stone](../images/switchback/discoveries/fire-stone.webp) — A loose, irregular, faceted warm grey fieldstone from a fire ring. Show soot, grain and chips. Carve “home” deep into the stone by hand in lowercase. Let light rake across the grooves.
- [Luggage tag](../images/switchback/discoveries/luggage-tag.webp) — A worn saddle-brown leather luggage tag with stitched edges, a strap and a brass buckle. Press “long way” deep into the leather in lowercase typewriter lettering.
- [Packing list](../images/switchback/discoveries/packing-list.webp) — A warm, creased sheet of ruled notebook paper torn along the top. Add a carabiner doodle and blue ballpoint check marks for chalk, tape, warm socks, a brush and a marmalade sandwich. Write “Remember to actually eat the sandwich.”
- [Book margin](../images/switchback/discoveries/book-margin.webp) — An open green clothbound mathematics book. Draw graphs on the left. Handwrite “Check the small cases first. Draw the graph. Try a basis change. Check the indices again.” in blue ink on the right. Cover the following line with a coffee stain.

The Sri Lankan desk flag uses vector shapes extruded into thin meshes from [Flag of Sri Lanka.svg](https://commons.wikimedia.org/wiki/File:Flag_of_Sri_Lanka.svg), attributed on Commons to Sri Lanka, with vectorization by Zscout370 and Mike Rohsopht, and marked public domain. The Canadian flag is authored mesh geometry. Three.js SVGLoader is copied with the same dependency license.
