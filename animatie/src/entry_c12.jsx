import { registerRoot, Composition } from 'remotion';
import React from 'react';
import { makeGeneric } from './janssen_generic';
import t from './timing_c12.json';
import s from './spec_c12.json';

const FPS = 30;
const C = makeGeneric(t, s);
const Root = () => (<>
  <Composition id="Clip12" component={C} durationInFrames={Math.ceil(t.total * FPS)} fps={FPS} width={1920} height={1080} />
</>);
registerRoot(Root);
