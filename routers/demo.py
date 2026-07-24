from fastapi import APIRouter, HTTPException
from models.demo import DemoData
# from backend.app import DemoData
from database import demo_collection, slot_collection
from bson import ObjectId
from email_service import send_email
import os
# import DemoData


router = APIRouter(
    prefix="/demo",
    tags=["Demo"]
)

@router.post("/")
async def demo(data: DemoData):
    # print(data)
    result = demo_collection.insert_one({
        "name": data.name,
        "phone": data.phone,
        "email": data.email,
        "level": data.level,
        "goal": data.goal,
        "slot_id": data.slot_id
    })
    slot = slot_collection.find_one({
        "_id": ObjectId(data.slot_id)
    })

    if not slot:
        raise HTTPException(
            status_code=404,
            detail="Slot not found."
        )

    if slot["booked"]:
        raise HTTPException(
            status_code=400,
            detail="This slot has already been booked."
        )
    slot_collection.update_one(
        {
            "_id": ObjectId(data.slot_id)
        },
        {
            "$set": {
                "booked": True,
                "bookedBy": data.email
            }
        }
    )

    admin_body = f"""
    New Demo Booking

    Name: {data.name}
    Email: {data.email}
    Phone: {data.phone}

    Level: {data.level}
    Goal: {data.goal}

    Date: {slot["date"]}
    Time: {slot["startTime"]} - {slot["endTime"]}

    Meeting Link: {slot["meetingLink"]}
    """

    send_email(
        os.getenv("ADMIN_EMAIL"),
        "New Demo Class Booking",
        admin_body,
        "plain"
    )

    html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
</head>

<body style="margin:0;padding:0;background:#f4f4f7;font-family:Arial,Helvetica,sans-serif;">

<table width="100%" cellpadding="0" cellspacing="0" style="background:#f4f4f7;padding:40px 0;">
<tr>
<td align="center">

<table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff;border-radius:12px;overflow:hidden;box-shadow:0 8px 30px rgba(0,0,0,.08);">

<tr>
<td align="center" style="background:#B91C1C;padding:40px;color:white;">
<div style="font-size:38px;">🇩🇪</div>
<h1 style="margin:10px 0 0;font-size:30px;font-weight:bold;">
The Deutschbrücke
</h1>

<p style="margin-top:8px;font-size:16px;opacity:.9;">
German Language Academy
</p>
</td>
</tr>

<tr>
<td style="padding:40px;">

<h2 style="margin-top:0;color:#111827;">
🎉 Your Demo Class Request Has Been Received!
</h2>

<p style="font-size:16px;color:#555;line-height:1.7;">
Hi <strong>{data.name}</strong>,
</p>

<p style="font-size:16px;color:#555;line-height:1.7;">
Thank you for booking a <strong>FREE German Demo Class</strong>.
We're excited to help you begin your German learning journey.
</p>

<p style="font-size:16px;color:#555;line-height:1.7;">
Our team has successfully received your request and will contact you shortly to schedule your demo session.
</p>

<div style="
background:#f9fafb;
border:1px solid #e5e7eb;
border-radius:10px;
padding:25px;
margin:35px 0;
">

<h3 style="margin-top:0;color:#111827;">
📋 Booking Details
</h3>

<table width="100%" style="font-size:15px;color:#444;line-height:2;">

<tr>
<td><strong>Name</strong></td>
<td>{data.name}</td>
</tr>

<tr>
<td><strong>Email</strong></td>
<td>{data.email}</td>
</tr>

<tr>
<td><strong>Phone</strong></td>
<td>{data.phone}</td>
</tr>

<tr>
<td><strong>Current Level</strong></td>
<td>{data.level}</td>
</tr>

<tr>
<td><strong>Learning Goal</strong></td>
<td>{data.goal}</td>
</tr>

<tr>
<td><strong>Demo Slot</strong></td>
<td>{slot["date"]} | {slot["startTime"]} - {slot["endTime"]}</td>
</tr>

<tr>
<td><strong>Meeting Id</strong></td>
<td>{slot["meetingLink"]}</td>
</tr>

</table>

</div>

<h3 style="color:#111827;">
What Happens Next?
</h3>

<table cellpadding="8">

<tr>
<td>✅</td>
<td>Our team will review your request.</td>
</tr>

<tr>
<td>📞</td>
<td>We'll contact you within 24 hours.</td>
</tr>

<tr>
<td>🎓</td>
<td>Your demo class will be scheduled at a convenient time.</td>
</tr>

<tr>
<td>🗺️</td>
<td>You'll receive a personalized learning roadmap.</td>
</tr>

</table>

<div style="text-align:center;margin:40px 0;">

<a href="https://the-deutsch-brucke-be.vercel.app/"
style="
background:#B91C1C;
color:white;
padding:15px 32px;
border-radius:8px;
text-decoration:none;
font-weight:bold;
display:inline-block;
">
Visit Our Website
</a>

</div>

<p style="font-size:15px;color:#555;line-height:1.8;">
If you have any questions before your demo session, simply reply to this email—we'll be happy to assist you.
</p>

<p style="font-size:16px;color:#111827;margin-top:35px;">
Best Regards,
<br><br>
<strong>Deutschbrücke Team</strong><br>
</p>

</td>
</tr>

<tr>
<td style="
background:#f9fafb;
padding:25px;
text-align:center;
font-size:13px;
color:#6b7280;
">

This is an automated confirmation email.<br><br>

© 2026 Charvi Sharma German Language Academy<br>

New Delhi, India

</td>
</tr>

</table>

</td>
</tr>
</table>

</body>
</html>
"""

    send_email(
        data.email,
        "Demo Class Booking Confirmation",
        html,
        "html"
    )

    return {
        "success": True,
        "message": "Demo booked successfully"
    }
# help
