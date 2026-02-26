from datetime import datetime, timedelta

start_date_str = input_data.get('start_date') 
weeks_str = input_data.get('length_weeks')

dt_object = datetime.strptime(start_date_str[:10], '%Y-%m-%d')
    
    # B. Asignar la hora fija: 15:00:00 (3 PM)
start_datetime = dt_object.replace(hour=15, minute=0, second=0)
    
    # C. Calcular la duración
weeks = int(weeks_str) if weeks_str else 0
duration = timedelta(weeks=weeks)
    
    # D. Calcular fecha final
end_datetime = start_datetime + duration
    
    # ==========================================
    # 3. SALIDA (OUTPUT)
    # ==========================================
    # Google Calendar prefiere formato ISO: "2023-10-25T15:00:00"
    
output = {
    'start_date_time': start_datetime.isoformat(),
    'end_date_time': end_datetime.isoformat(),
        # Extras por si los necesitas para emails:
    'human_start': start_datetime.strftime('%d/%m/%Y a las %H:%M'),
    'human_end': end_datetime.strftime('%d/%m/%Y a las %H:%M')
    }

return output