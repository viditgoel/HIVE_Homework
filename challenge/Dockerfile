FROM mkassaian/docker-challenge:latest

# Fixed entrypoint
COPY entrypoint.sh /entrypoint.sh

# HAProxy configuration
COPY haproxy.cfg /usr/local/etc/haproxy/haproxy.cfg

# nginx configurations
COPY nginx01.conf /etc/nginx/nginx01.conf
COPY nginx02.conf /etc/nginx/nginx02.conf
COPY nginx03.conf /etc/nginx/nginx03.conf

# Custom HTTP response
COPY index.html /var/www/html/index.html
COPY solution.txt /solution.txt

# Challenge solution documentation
COPY solution.txt /solution.txt

RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/bin/sh", "-c", "/entrypoint.sh"]
