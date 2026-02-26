country_code = {'India' : '0091',
                'australia' : '0025'}

print("Country code of India is -")
print(country_code.get('India', 'Not found'))

print("Country code of Australia is -")
print(country_code.get('australia', 'Not found'))