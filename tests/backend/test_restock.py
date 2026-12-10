"""
Tests for restocking API endpoints (recommendations and restock orders).
"""
from datetime import date, timedelta

import pytest

import main


@pytest.fixture(autouse=True)
def clear_restock_orders():
    """Restock orders live in module memory; reset between tests."""
    main.restock_orders.clear()
    yield
    main.restock_orders.clear()


class TestRestockRecommendations:
    """Test suite for GET /api/restock/recommendations."""

    def test_zero_budget_recommends_nothing(self, client):
        response = client.get("/api/restock/recommendations", params={"budget": 0})
        assert response.status_code == 200
        data = response.json()
        assert data["items"] == []
        assert data["total_cost"] == 0
        assert data["max_budget"] > 0

    def test_large_budget_recommends_all_candidates(self, client):
        data = client.get("/api/restock/recommendations", params={"budget": 10**9}).json()
        assert data["total_cost"] == pytest.approx(data["max_budget"])
        for item in data["items"]:
            assert item["quantity"] > 0
            assert item["line_total"] == pytest.approx(item["quantity"] * item["unit_cost"], abs=0.01)

    @pytest.mark.parametrize("budget", [50, 500, 1000, 2000, 3000])
    def test_total_never_exceeds_budget(self, client, budget):
        data = client.get("/api/restock/recommendations", params={"budget": budget}).json()
        assert data["total_cost"] <= budget
        assert data["remaining_budget"] == pytest.approx(budget - data["total_cost"], abs=0.01)

    def test_items_sorted_by_demand_growth(self, client):
        items = client.get("/api/restock/recommendations", params={"budget": 10**9}).json()["items"]
        quantities = [i["quantity"] for i in items]
        assert quantities == sorted(quantities, reverse=True)

    def test_greedy_skips_item_that_does_not_fit(self, client, monkeypatch):
        forecasts = [
            {"item_sku": "BIG", "item_name": "Big", "current_demand": 0, "forecasted_demand": 100,
             "unit_cost": 10.0, "lead_time_days": 5},
            {"item_sku": "MID", "item_name": "Mid", "current_demand": 0, "forecasted_demand": 50,
             "unit_cost": 100.0, "lead_time_days": 5},
            {"item_sku": "SMALL", "item_name": "Small", "current_demand": 0, "forecasted_demand": 10,
             "unit_cost": 1.0, "lead_time_days": 5},
            {"item_sku": "FLAT", "item_name": "Flat", "current_demand": 10, "forecasted_demand": 10,
             "unit_cost": 1.0, "lead_time_days": 5},
        ]
        monkeypatch.setattr(main, "demand_forecasts", forecasts)
        data = client.get("/api/restock/recommendations", params={"budget": 1100}).json()
        # BIG (1000) fits, MID (5000) does not, SMALL (10) still fits; FLAT has no growth
        assert [i["item_sku"] for i in data["items"]] == ["BIG", "SMALL"]
        assert data["total_cost"] == 1010
        assert data["max_budget"] == 6010

    def test_negative_budget_rejected(self, client):
        response = client.get("/api/restock/recommendations", params={"budget": -1})
        assert response.status_code == 422


class TestRestockOrders:
    """Test suite for /api/restock-orders."""

    def test_create_order(self, client):
        response = client.post("/api/restock-orders", json={"budget": 10**9})
        assert response.status_code == 201
        order = response.json()
        assert order["order_number"] == "RST-0001"
        assert order["status"] == "Submitted"
        assert order["items"]
        assert order["lead_time_days"] == max(i["lead_time_days"] for i in order["items"])
        expected = date.today() + timedelta(days=order["lead_time_days"])
        assert order["expected_delivery"] == expected.isoformat()
        assert order["submitted_date"] == date.today().isoformat()

    def test_create_order_with_empty_recommendation(self, client):
        response = client.post("/api/restock-orders", json={"budget": 0})
        assert response.status_code == 400
        assert main.restock_orders == []

    def test_create_order_negative_budget_rejected(self, client):
        response = client.post("/api/restock-orders", json={"budget": -5})
        assert response.status_code == 422

    def test_list_orders_newest_first(self, client):
        assert client.get("/api/restock-orders").json() == []
        client.post("/api/restock-orders", json={"budget": 500})
        client.post("/api/restock-orders", json={"budget": 10**9})
        orders = client.get("/api/restock-orders").json()
        assert [o["order_number"] for o in orders] == ["RST-0002", "RST-0001"]
