#!/bin/bash -x
#set -e 

# reqiured
mkdir /edx/var/log/cms
mkdir /edx/var/log/lms
cp ci/config/cms.auth.default.json /edx/app/edxapp/cms.auth.json
cp ci/config/cms.env.default.json /edx/app/edxapp/cms.env.json
cp ci/config/lms.auth.default.json /edx/app/edxapp/lms.auth.json
cp ci/config/lms.env.default.json /edx/app/edxapp/lms.env.json
cp ci/patch_env_common.py /tmp/patch_env_common.py
python /tmp/patch_env_common.py
cp ci/patch_env_test.py /tmp/patch_env_test.py
python /tmp/patch_env_test.py
cp ci/patch_logsettings.py3 /tmp/patch_logsettings.py
python /tmp/patch_logsettings.py


# install dependencies
cd /edx/app/edxapp/edx-platform
rm -rf node_modules
npm cache clean -f
npm install
pip install --no-cache-dir -r requirements.txt
pip install --no-cache-dir -r requirements-testing.txt
pip install -e .


# nose dependency issue
rm -rf /usr/local/lib/python3.13/site-packages/nose
cp -R /edx/app/edxapp/edx-platform/ci/py313/test-stubs/nose /usr/local/lib/python3.13/site-packages/nose

# run testing
python scripts/trans.py --all --settings=aws
paver test_system -s lms -C -c --cov-append --fasttest
paver test_system -s cms -C -c --cov-append --fasttest
paver test_lib -C -c --cov-append
paver coverage
