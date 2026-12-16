import test from 'node:test';
import assert from 'node:assert/strict';
import {statSync} from 'node:fs';
import {CABIN_NOTES,DISCOVERIES} from '../js/cabin-notes.mjs';
import {isRoute} from '../js/puzzles.mjs';

test('each cabin note has a discovery and its static artwork exists',()=>{
  for(const {id} of CABIN_NOTES)assert.ok(DISCOVERIES[id],id);
  for(const [id,item] of Object.entries(DISCOVERIES)){
    assert.ok(item.title,id);
    if(id==='reward-sign')continue; // The sign is live text.
    assert.ok(item.alt,id);
    if(item.canvas||typeof item.src==='function')continue;
    assert.match(item.src,/^\/images\//);
    assert.ok(statSync(new URL('..'+item.src,import.meta.url)).size>0,id);
  }
});

test('the accessible clues match the route and the empty mug keeps its secret',async()=>{
  const fragments=['warm-mug','bridge-note','camp-note'].map(id=>DISCOVERIES[id].alt.match(/“(.+?)”/)[1]);
  assert.ok(await isRoute(fragments.join(' ')));
  assert.ok(!DISCOVERIES['empty-mug'].alt.includes(fragments[0]));
});
