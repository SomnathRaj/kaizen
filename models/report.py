from flask import jsonify
from extensions import db
from sqlalchemy import func

class Report():
    __tablename__ = "sales_report"
    # __table_args__ = {"autoload_with": db.engine}

    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)

    # @classmethod
    # def getOrderCount(self):
    #     results = (
    #     self.db.session.query(
    #         self.is_subscription,
    #         func.count(self.id).label("total_count")
    #     )
    #     .group_by(self.is_subscription)
    #     .all()
    #     )

    #     # Convert result to list of dicts
    #     return jsonify(results)