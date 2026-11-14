from main import disp
from adapter.flask_render.RDB import db
import sys
import os
from flask_migrate import Migrate,upgrade,migrate,init,revision
# from flask_script import Manager,Server
mig = Migrate(disp.app,db,render_as_batch=True)
with disp.app.app_context():
    if sys.argv[1] == "migrate":
        migrate()
    elif sys.argv[1] == "upgrade":
        upgrade()
    elif sys.argv[1] == "init":
        init()
    elif sys.argv[1] == "reinit":
        os.system("rm -r ./migrations")
        init()
    elif sys.argv[1] == "revision":
        revision()