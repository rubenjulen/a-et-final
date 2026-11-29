import { registerRoot, Composition } from 'remotion';
import React from 'react';
import { Clip20b } from './Clip20b';
import t from './timing_c20b.json';

const FPS = 30;
const Root = () => (<>
  <Composition id="Clip20b" component={Clip20b} durationInFrames={Math.ceil(t.total * FPS)} fps={FPS} width={1920} height={1080} />
</>);
registerRoot(Root);
