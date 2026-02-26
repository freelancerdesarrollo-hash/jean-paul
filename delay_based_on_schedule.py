import datetime

def adjust_airtable_time(utc_time_str, tz_offset_hours):
    """
    Takes an Airtable UTC time string, converts to the specified timezone,
    adjusts the time based on specific rules, and returns a new UTC string.
    """
    
    # 1. Parse the ISO 8601 string safely into a timezone-aware datetime object
    # Older Python versions (<3.11) struggle with 'Z' so we replace it with '+00:00'
    utc_time_str = utc_time_str.replace("Z", "+00:00")
    dt_utc = datetime.datetime.fromisoformat(utc_time_str)

    # 2. Convert to the specific target timezone dynamically using an offset
    target_tz = datetime.timezone(datetime.timedelta(hours=tz_offset_hours))
    dt_local = dt_utc.astimezone(target_tz)

    # 3. Calculate time in minutes since midnight for clear boundary logic
    minutes = dt_local.hour * 60 + dt_local.minute

    # Default settings
    target_hour = 12
    days_to_add = 0

    # -- Apply the time bucket logic --
    
    # Condition 1: Between 08:00 AM and 12:00 PM (480 to 720 minutes)
    if 480 <= minutes <= 720:
        target_hour = 12
        
    # Condition 2: Between 12:01 PM and 18:00 (721 to 1080 minutes)
    elif 720 < minutes <= 1080:
        target_hour = 18
        
    # Condition 3a: After 18:00 until 23:59 (>1080 minutes)
    # Output is 12:00 PM the *next* day
    elif minutes > 1080:
        target_hour = 12
        days_to_add = 1
        
    # Condition 3b: From 00:00 AM until 07:59 AM (<480 minutes)
    # Output is 12:00 PM the *same* day
    else:
        target_hour = 12

    # 4. Construct the new local datetime based on the logic
    new_dt_local = dt_local.replace(
        hour=target_hour, 
        minute=0, 
        second=0, 
        microsecond=0
    ) + datetime.timedelta(days=days_to_add)

    # 5. Convert back to UTC and format exactly as Airtable expects
    new_dt_utc = new_dt_local.astimezone(datetime.timezone.utc)
    return new_dt_utc.strftime("%Y-%m-%dT%H:%M:%S.000Z")

tz = inputData['tz']
time = inputData['created_time']
result = adjust_airtable_time(time, int(tz))

return {result: result}