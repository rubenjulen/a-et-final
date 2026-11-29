import { registerRoot, Composition } from 'remotion';
import React from 'react';
import { makeGeneric } from './janssen_generic';
import t from './timing_c20.json';
import s from './spec_c20.json';

const FPS = 30;
const C = makeGeneric(t, s);
const Root = () => (<>
  <Composition id="Clip20" component={C} durationInFrames={Math.ceil(t.total * FPS)} fps={FPS} width={1920} height={1080} />
</>);
registerRoot(Root);
