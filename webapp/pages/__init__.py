from webapp.route import Route

from .blog import blog_routes
from .contact import contact
from .home import home
from .page404 import page404
from .resume import resume
from .work import work_routes

routes = [
    *[r for r in locals().values() if isinstance(r, Route) and r.add_as_page],
    *blog_routes,
    *work_routes,
]

print("routes", routes)
