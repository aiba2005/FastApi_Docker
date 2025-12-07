import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent
sys.path.append(str(ROOT_DIR.parent))



from fastapi import FastAPI
import uvicorn
from starlette.middleware.sessions import SessionMiddleware
from auction_app.admin.setup import setup_admin
from auction_app.api import car, feedback, auth, auction, bid, cart, favorite
from auction_app.config import SECRET_KEY


auction_app = FastAPI()
auction_app.include_router(car.car_router)
auction_app.include_router(feedback.feedback_router)
auction_app.include_router(auth.auth_router)
auction_app.include_router(auction.auction_router)
auction_app.include_router(bid.bid_router)
auction_app.include_router(cart.cart_router)
auction_app.include_router(favorite.favorite_router)
auction_app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY)
setup_admin(auction_app)














if __name__ == '__main__':
    uvicorn.run(auction_app, host='127.0.0.1', port=8080)