from fastapi import FastAPI
from lab6_intelligent_search.models.route_models import RouteRequest
from lab6_intelligent_search.services.search_service import find_route

app = FastAPI()
@app.get('/')
def home():
    return {
        'message': 'API de busqueda inteligente',
        'post_endpoint': '/find-route',
        'get_example': '/find-route?start=A&goal=F'
    }

@app.post('/find-route')
def search_route(request: RouteRequest):
    return find_route(request.start, request.goal)

@app.get('/find-route')
def search_route_get(start: str = 'A', goal: str = 'F'):
    return find_route(start, goal)
