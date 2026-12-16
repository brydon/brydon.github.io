import {RED_HERRING_FACT,RED_HERRING_ASIDE} from './poster-history.mjs';

// Only the three fixed notes have static corners. All other hit areas follow the scene.
export const CABIN_NOTES=[
  {id:'coffee-recipe',vertices:[[1.57,1.112,.43],[1.80,1.112,.43],[1.80,1.112,.68],[1.57,1.112,.68]]},
  {id:'gear-list',vertices:[[2.08,2.80,1.48],[2.08,2.80,1.74],[2.08,2.52,1.74],[2.08,2.52,1.48]]},
  {id:'book-margin',vertices:[[-1.80,1.97,-1.57],[-1.80,1.97,-1.04],[-1.80,1.67,-1.04],[-1.80,1.67,-1.57]]}
];

// Titles name the dialog for assistive technology. The objects carry the visible words.
export const DISCOVERIES={
  'camp-note':{
    title:'A carving in the stone',src:'/images/switchback/discoveries/fire-stone.webp',
    alt:'A stone from the fire ring with “home” carved into it.'
  },
  'porch-helmet':{
    title:'Shoei Neotec 3',canvas:scene=>scene.helmetImage(),
    alt:'A charcoal modular riding helmet with a closed black visor.'
  },
  'bridge-note':{
    title:'The luggage tag',src:'/images/switchback/discoveries/luggage-tag.webp',
    alt:'A stitched luggage tag with “long way” pressed into the leather.'
  },
  'gear-list':{
    title:'In the side pocket',src:'/images/switchback/discoveries/packing-list.webp',
    alt:'A folded packing list. Chalk. Tape. Warm socks. A brush. A marmalade sandwich. Remember to actually eat the sandwich.'
  },
  'book-margin':{
    title:'In the margin',src:'/images/switchback/discoveries/book-margin.webp',
    alt:'Check the small cases first. Draw the graph. Try a basis change. Check the indices again. There is a coffee stain over the next sentence.'
  },
  'wall-poster':{
    title:'A fish fact',src:'/images/switchback/posters/red-herring.svg',
    alt:`Yellow sticky note with a red fish doodle. ${RED_HERRING_FACT} ${RED_HERRING_ASIDE}`
  },
  'coffee-recipe':{
    title:'Gesha, on a slow morning',src:'/images/switchback/gesha-recipe.png',linkOriginal:true,
    alt:'Gesha slow morning. 18 g coffee, 300 g water, medium-fine, 95–98 degrees Celsius. Rinse filter, add coffee, bloom 60 g for 45 seconds, pour to 180 g then 300 g, draw down. Aim for 2.5–3.5 minutes. Cool and enjoy. Flowers and citrus. Good coffee, brighter days.'
  },
  'service-note':{
    title:'A scrap of paper',src:'/images/switchback/service-064.png',linkOriginal:true,
    alt:'A scrap of paper with printed characters'
  },
  'couple-portrait':{
    title:'A Lovely Coufle',src:'/images/switchback/brydon-and-wife.png',
    alt:'Pixel-art selfie of Brydon and his wife at sunset in front of the Toronto skyline and the CN Tower.'
  },
  'desk-notebook':{
    title:'Drawing hands',src:'/images/switchback/robot-drawing-hands.png',
    alt:'A graphite sketch of two robot hands drawing one another, with articulated fingers and unfinished pencil lines fading into the paper.'
  },
  chalkboard:{
    title:'Working notes',src:scene=>scene.chalkboardImage(),
    alt:'Chalk diagrams of Delaney chambers and a hexagonal tiling, the circulant C12(1,3,4), a sparse companion matrix with its matching intercyclic digraph, and a schematic supercritical Hopf bifurcation for the chemostat.'
  },
  'wedding-ring':{
    title:'A most precious item',canvas:scene=>scene.ringImage(),alt:'A plain gold wedding band.',
    caption:'You have the overwhelming sense that this is a most precious item. That you should keep it secret, and keep it safe.'
  },
  'empty-mug':{title:'The desk mug',canvas:scene=>scene.mugImage(),alt:'An empty mug. The glaze feels cool.'},
  'warm-mug':{title:'The warm mug',canvas:scene=>scene.mugImage(),alt:'A mug full of coffee. The glaze reads “take the”.'},
  'reward-sign':{title:'The long way home'}
};
