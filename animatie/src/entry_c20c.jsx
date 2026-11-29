import { registerRoot, Composition } from 'remotion';
import React from 'react';
import { Clip20c } from './Clip20c';
import t from './timing_c20c.json';

const FPS = 30;
const Root = () => (<>
  <Composition id="Clip20c" component={Clip20c} durationInFrames={Math.ceil(t.total * FPS)} fps={FPS} width={1920} height={1080} />
</>);
registerRoot(Root);
