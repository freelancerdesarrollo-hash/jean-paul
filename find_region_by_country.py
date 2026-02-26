import json

countries_data = {
  "+54": {"country_code": "AR", "country_name": "Argentina", "iso_region": "Americas", "tz": "-3"},
  "+591": {"country_code": "BO", "country_name": "Bolivia", "iso_region": "Americas", "tz": "-4"},
  "+55": {"country_code": "BR", "country_name": "Brazil", "iso_region": "Americas", "tz": "-3"},
  "+1": {"country_code": "CA", "country_name": "Canada", "iso_region": "Americas", "tz": "-5"},
  "+56": {"country_code": "CL", "country_name": "Chile", "iso_region": "Americas", "tz": "-4"},
  "+57": {"country_code": "CO", "country_name": "Colombia", "iso_region": "Americas", "tz": "-5"},
  "+506": {"country_code": "CR", "country_name": "Costa Rica", "iso_region": "Americas", "tz": "-6"},
  "+53": {"country_code": "CU", "country_name": "Cuba", "iso_region": "Americas", "tz": "-5"},
  "+1809": {"country_code": "DO", "country_name": "Dominican Republic", "iso_region": "Americas", "tz": "-4"},
  "+593": {"country_code": "EC", "country_name": "Ecuador", "iso_region": "Americas", "tz": "-5"},
  "+34": {"country_code": "ES", "country_name": "Spain", "iso_region": "Europa", "tz": "+1"},
  "+502": {"country_code": "GT", "country_name": "Guatemala", "iso_region": "Americas", "tz": "-6"},
  "+504": {"country_code": "HN", "country_name": "Honduras", "iso_region": "Americas", "tz": "-6"},
  "+52": {"country_code": "MX", "country_name": "Mexico", "iso_region": "Americas", "tz": "-6"},
  "+505": {"country_code": "NI", "country_name": "Nicaragua", "iso_region": "Americas", "tz": "-6"},
  "+507": {"country_code": "PA", "country_name": "Panama", "iso_region": "Americas", "tz": "-5"},
  "+51": {"country_code": "PE", "country_name": "Peru", "iso_region": "Americas", "tz": "-5"},
  "+1787": {"country_code": "PR", "country_name": "Puerto Rico", "iso_region": "Americas", "tz": "-4"},
  "+595": {"country_code": "PY", "country_name": "Paraguay", "iso_region": "Americas", "tz": "-4"},
  "+503": {"country_code": "SV", "country_name": "El Salvador", "iso_region": "Americas", "tz": "-6"},
  "+598": {"country_code": "UY", "country_name": "Uruguay", "iso_region": "Americas", "tz": "-3"},
  "+58": {"country_code": "VE", "country_name": "Venezuela", "iso_region": "Americas", "tz": "-4"},
  "+447": {"country_code": "UK", "country_name": "Reino Unido", "iso_region": "Europa", "tz": "0"}
}

def get_country_info(phone_number):
    # 1. Clean the input (remove spaces/dashes)
    phone = phone_number.strip().replace(" ", "").replace("-", "")
    
    # 2. Sort keys by length (Longest first) to ensure +1809 matches before +1
    sorted_prefixes = sorted(countries_data.keys(), key=len, reverse=True)
    
    # 3. Iterate and check
    for prefix in sorted_prefixes:
        if phone.startswith(prefix):
            info = countries_data[prefix]
            return {
                'name': info['country_name'], 
                'iso': info['iso_region'],
                'tz': info['tz']
            }
    
    return None
result = get_country_info(input_data['phone_number'])

return result