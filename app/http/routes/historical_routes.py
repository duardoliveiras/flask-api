

from flask import Blueprint

from app.services.historical_service import HistoricalService


historical_bp = Blueprint("historical", __name__, url_prefix="/historical")

@historical_bp.get("/<int:year>")
def get_amount(year: int):
    historical_service = HistoricalService()
    amount = historical_service.get_amount(year)

    return f'''
        <h1>Amount in {year} = {amount}</h1>
    '''