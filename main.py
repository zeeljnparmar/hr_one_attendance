# import requests
# from datetime import datetime
# import pytz

# # Convert current UTC time to IST
# ist = pytz.timezone('Asia/Kolkata')
# now_ist = datetime.now(ist)
# punch_time = now_ist.strftime('%Y-%m-%dT%H:%M')
# # Step 1: Login and get access token
# login_url = "https://gateway.app.hrone.cloud/oauth2/token"
# login_payload = {
#     "username": "krishiben.godhani@vinculumgroup.com",
#     "password": "Ashok1968!",
#     "grant_type": "password",
#     "loginType": "1",
#     "companyDomainCode": "vinculum",
#     "isUpdated": "0",
#     "validSource": "Y",
#     "deviceName": "Chrome-unknown"
# }

# session = requests.Session()

# headers = {
#     "Content-Type": "application/x-www-form-urlencoded",
#     "User-Agent": "Mozilla/5.0",
#     "Accept": "application/json, text/plain, */*",
#     "origin": "https://app.hrone.cloud",
#     "referer": "https://app.hrone.cloud/",
# }

# response = session.post(login_url, data=login_payload, headers=headers)

# if response.status_code == 200 and "access_token" in response.json():
#     access_token = response.json()["access_token"]
#     print("✅ Login successful.")
#     resp = requests.get('https://geo.brdtest.com/mygeo.json')
#     print(resp.json())
#     # Step 2: Get employee ID
#     session.headers.update({
#         "Authorization": f"Bearer {access_token}",
#         "domaincode": "vinculum",
#         "hrone-refresh-header": "true",
#         "x-requested-with": "https://app.hrone.cloud",
#         "Content-Type": "application/json"
#     })

#     user_detail_url = "https://app.hrone.cloud/api/LogOnUser/LogOnUserDetail"
#     user_detail_resp = session.get(user_detail_url)

#     if user_detail_resp.status_code == 200 and "employeeId" in user_detail_resp.json():
#         employee_id = user_detail_resp.json()["employeeId"]
#         print(f"👤 Employee ID: {employee_id}")

#         # Step 3: Mark Attendance
#         attendance_url = "https://app.hrone.cloud/api/timeoffice/mobile/checkin/Attendance/Request"

#         current_time = datetime.now().strftime("%Y-%m-%dT%H:%M")

#         attendance_payload = {
#             "requestType": "A",
#             "applyRequestSource": 10,
#             "employeeId": employee_id,
#             "latitude": "",
#             "longitude": "",
#             "geoAccuracy": "",
#             "geoLocation": "",
#             "punchTime": punch_time,
#             "remarks": "",
#             "uploadedPhotoOneName": "",
#             "uploadedPhotoOnePath": "",
#             "uploadedPhotoTwoName": "",
#             "uploadedPhotoTwoPath": "",
#             "attendanceSource": "W",
#             "attendanceType": "Online"
#         }

#         attendance_resp = session.post(attendance_url, json=attendance_payload)

#         if attendance_resp.status_code == 200:
#             print("✅ Attendance marked successfully!")
#             print(attendance_resp.json())
#         else:
#             print("❌ Failed to mark attendance.")
#             print(attendance_resp.status_code, attendance_resp.text)
#     else:
#         print("❌ Failed to get employee ID.")
#         print(user_detail_resp.status_code, user_detail_resp.text)
# else:
#     print("❌ Login failed.")
#     print(response.status_code, response.text)

import requests
from datetime import datetime
import pytz
import os

# Try to load environment variables from a .env file for local development
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Convert current UTC time to IST
ist = pytz.timezone('Asia/Kolkata')
now_ist = datetime.now(ist)
punch_time = now_ist.strftime('%Y-%m-%dT%H:%M')

blocked_dates = [
    '2026-03-04T00:00:00',
    '2026-04-03T00:00:00',
    '2026-08-15T00:00:00',
    '2026-10-02T00:00:00',
    '2026-10-20T00:00:00',
    '2026-11-09T00:00:00',
    '2026-12-25T00:00:00',
    '2026-02-03T00:00:00',
    '2026-02-04T00:00:00',
    '2026-02-05T00:00:00',
    '2026-08-28T00:00:00'
]

# Convert blocked dates to date objects
blocked_dates = [datetime.fromisoformat(d).date() for d in blocked_dates]

# Get today's date in IST
today_date = now_ist.date()

def mark_attendance_job():
    # Check if today's date is blocked
    if today_date in blocked_dates:
        msg = "Code will not run today — it's a blocked date."
        print(msg)
        return {"success": True, "status": "blocked", "message": msg}

    print("Code can run today.")

    username = os.environ.get("HR_ONE_USERNAME", "zeel.parmar@vinculumgroup.com")
    password = os.environ.get("HR_ONE_PASSWORD", "@Zeel_357_03012001")

    login_url = "https://gateway.app.hrone.cloud/oauth2/token"
    login_payload = {
        "username": username,
        "password": password,
        "grant_type": "password",
        "loginType": "1",
        "companyDomainCode": "vinculum",
        "isUpdated": "0",
        "validSource": "Y",
        "deviceName": "Chrome-unknown"
    }

    session = requests.Session()

    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json, text/plain, */*",
        "origin": "https://app.hrone.cloud",
        "referer": "https://app.hrone.cloud/",
    }

    try:
        response = session.post(login_url, data=login_payload, headers=headers)
    except Exception as e:
        msg = f"Network error during login: {str(e)}"
        print(f"❌ {msg}")
        return {"success": False, "status": "error", "message": msg}

    if response.status_code == 200 and "access_token" in response.json():
        access_token = response.json()["access_token"]
        print("✅ Login successful.")
        
        try:
            resp = requests.get('https://geo.brdtest.com/mygeo.json', timeout=5)
            print("Geo info:", resp.json())
        except Exception as e:
            print("Warning: Could not fetch geo info:", str(e))

        # Step 2: Get employee ID
        session.headers.update({
            "Authorization": f"Bearer {access_token}",
            "domaincode": "vinculum",
            "hrone-refresh-header": "true",
            "x-requested-with": "https://app.hrone.cloud",
            "Content-Type": "application/json"
        })

        user_detail_url = "https://app.hrone.cloud/api/LogOnUser/LogOnUserDetail"
        try:
            user_detail_resp = session.get(user_detail_url)
        except Exception as e:
            msg = f"Network error fetching user details: {str(e)}"
            print(f"❌ {msg}")
            return {"success": False, "status": "error", "message": msg}

        if user_detail_resp.status_code == 200 and "employeeId" in user_detail_resp.json():
            employee_id = user_detail_resp.json()["employeeId"]
            print(f"👤 Employee ID: {employee_id}")

            # Step 3: Mark Attendance
            attendance_url = "https://app.hrone.cloud/api/timeoffice/mobile/checkin/Attendance/Request"

            attendance_payload = {
                "requestType": "A",
                "applyRequestSource": 10,
                "employeeId": employee_id,
                "latitude": "",
                "longitude": "",
                "geoAccuracy": "",
                "geoLocation": "",
                "punchTime": punch_time,
                "remarks": "",
                "uploadedPhotoOneName": "",
                "uploadedPhotoOnePath": "",
                "uploadedPhotoTwoName": "",
                "uploadedPhotoTwoPath": "",
                "attendanceSource": "W",
                "attendanceType": "Online"
            }

            try:
                attendance_resp = session.post(attendance_url, json=attendance_payload)
            except Exception as e:
                msg = f"Network error marking attendance: {str(e)}"
                print(f"❌ {msg}")
                return {"success": False, "status": "error", "message": msg}

            if attendance_resp.status_code == 200:
                msg = "Attendance marked successfully!"
                print(f"✅ {msg}")
                try:
                    resp_json = attendance_resp.json()
                    print(resp_json)
                except Exception:
                    resp_json = attendance_resp.text
                return {"success": True, "status": "success", "message": msg, "data": resp_json}
            else:
                msg = f"Failed to mark attendance. Status: {attendance_resp.status_code}, Response: {attendance_resp.text}"
                print(f"❌ {msg}")
                return {"success": False, "status": "failed", "message": msg}
        else:
            msg = f"Failed to get employee ID. Status: {user_detail_resp.status_code}, Response: {user_detail_resp.text}"
            print(f"❌ {msg}")
            return {"success": False, "status": "failed", "message": msg}
    else:
        msg = f"Login failed. Status: {response.status_code}, Response: {response.text}"
        print(f"❌ {msg}")
        return {"success": False, "status": "failed", "message": msg}

if __name__ == '__main__':
    result = mark_attendance_job()
    print("Execution Result:", result)

