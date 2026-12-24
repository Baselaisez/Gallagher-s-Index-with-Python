/* page_ready.js (v380-SIZE) — one line for a tool that is started by hand, opens the reader page and WRITES what it reads there:
     require('./page_ready')();        prototype/reader.html is built first when it is not this tree's page (tools/page_data.py ensure)
     require('./page_ready')(FILE);    the same for a tool that takes another page; a page of its own is only refused when it has no data
   Git stores the page without its data, so after a clone or a branch switch the page on disk may be empty or another branch's while `git status` is
   clean. The tool stops here (exit 1) when there is no right page. Everything is said on stderr: some of these tools write their result to stdout. */
'use strict';
const cp = require('child_process'), fs = require('fs'), path = require('path');
const PAGE = path.join(__dirname, '..', 'prototype', 'reader.html');
module.exports = file => {
  file = path.resolve(file || PAGE);
  if (fs.realpathSync(file) === fs.realpathSync(PAGE)) {
    const r = cp.spawnSync('python3', [path.join(__dirname, 'page_data.py'), 'ensure'], { stdio: ['ignore', 2, 2] });
    if (r.error) console.error('page_ready: ' + r.error.message);
    if (r.status !== 0) process.exit(1);
  } else if (fs.readFileSync(file).includes('reader.html: data not filled in')) {   // page_data.STUB_MARK
    console.error('page_ready: ' + file + ' is the page as git stores it, without its data - run python3 tools/build_prototype.py and use the page it builds');
    process.exit(1);
  }
};
