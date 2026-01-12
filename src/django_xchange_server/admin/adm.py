import logging

from django.contrib.admin.sites import site
from django_xchange_server import __version__

site.site_title = "Django XChange Server"
site.site_header = "Django XChange Server admin console " + __version__
site.enable_nav_sidebar = True


logger = logging.getLogger(__name__)
