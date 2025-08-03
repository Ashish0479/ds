import requests
url='https://www.ibm.com/'
r=requests.get(url)
print(r.status_code)
print(r.encoding)
print(r.headers,"\n")

print(r.request.headers)


header=r.headers

print(header['date'])

print(r.text[:500])