import { registerRoot, Composition } from 'remotion';
import React from 'react';
import { Clip20d } from './Clip20d';
import t from './timing_c20d.json';

const FPS = 30;
const Root = () => (<>
  <Composition id="Clip20d" component={Clip20d} durationInFrames={Math.ceil(t.total * FPS)} fps={FPS} width={1920} height={1080} />
</>);
registerRoot(Root);
