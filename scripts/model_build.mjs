import { spawnSync } from 'node:child_process';

const pythonCmd = ['python', 'python3'].find((cmd) => {
  const probe = spawnSync(cmd, ['-c', 'import yaml'], { stdio: 'ignore' });
  return probe.status === 0;
});

if (!pythonCmd) {
  console.log('Skipping Python model:build (PyYAML not available; using pre-generated artifacts)');
  process.exit(0);
}

const build = spawnSync(pythonCmd, ['scripts/build_all.py'], { stdio: 'inherit' });
process.exit(build.status ?? 1);
