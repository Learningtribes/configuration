FROM alpine/git:2.54.0 AS builder
ARG GITHUB_TOKEN
RUN git clone -b py3-master https://oauth2:${GITHUB_TOKEN}@github.com/Learningtribes/platform.git /platform
RUN rm -rf /platform/.git

FROM python:3.13-slim

RUN useradd -u 1000 -G www-data -m edxapp
RUN apt-get update && apt-get install -y --no-install-recommends git libsasl2-dev libldap2-dev libssl-dev gettext libxml2-dev libxmlsec1-dev libxslt1-dev libxmlsec1t64-openssl xmlsec1 pkg-config default-libmysqlclient-dev curl build-essential libglib2.0-0t64 libx11-6 libxext6 libxrender1 graphviz && rm -rf /var/lib/apt/lists/*
RUN mkdir -p /edx/app/edxapp /edx/app/edxapp/themes  /edx/var/log/edx 
COPY celery_worker-entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh
COPY --from=builder /platform /edx/app/edxapp/edx-platform
COPY requirements.py3 /edx/app/edxapp/edx-platform/requirements.txt
RUN chown -R edxapp:edxapp /edx/app/edxapp /edx/app/edxapp/themes /edx/var/log


USER 1000
WORKDIR /edx/app/edxapp/edx-platform
RUN pip install --no-cache-dir -r requirements.txt
ENV PATH="/home/edxapp/.local/bin:/edx/app/edxapp/edx-platform/node_modules/.bin:$PATH"
ENV LANG="en_US.UTF-8"
ENV CONCURRENCY="10"
ENV LOGLEVEL="info"
ENV DJANGO_SETTINGS_MODULE="aws"
ENV PYTHONPATH="/edx/app/edxapp/edx-platform"
ENV SERVICE_VARIANT="lms"
ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]