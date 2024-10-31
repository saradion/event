import sys
import os

sys.path.insert(0, "/home/irirooyd/irhome/event2")

activate_this = '/home/irirooyd/irhome/event/venv/bin/activate_this.py'
exec(open(activate_this).read(), {'__file__': activate_this})


os.environ['DJANGO_SETTINGS_MODULE'] = 'event2.settings'

from django.core.wsgi import get_wsgi_application 
application = get_wsgi_application()

