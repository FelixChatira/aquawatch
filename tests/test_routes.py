from app import app

def test_homepage_returns_200():
	client = app.test_client()

	response = client.get("/")

	assert response.status_code == 200

def test_sum():
	assert 5 + 5 == 10

def test_valid_report_redirects_home():
	client = app.test_client()
	
	data={
		"location": "Zone A",
		"description": "Water outage since morning"
	}
	response = client.post("/reports", data=data)

	assert response.status_code == 302

def test_report_rejects_missing_location():
	client = app.test_client()

	data={
		"location": "",
		"description": "Water outage since morning"
	}

	response = client.post("/reports", data=data)

	assert response.status_code == 400

def test_report_rejects_missing_description():
	client = app.test_client()

	data={
		"location": "Zone A",
		"description": ""
	}

	response = client.post("reports", data=data)

	assert response.status_code == 400
