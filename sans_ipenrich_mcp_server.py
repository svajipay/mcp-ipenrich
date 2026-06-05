from mcp.server.fastmcp import FastMCP
import requests, base64
# Create an MCP server
mcp = FastMCP("SANS mcp server",host="0.0.0.0", port=7781,debug=False, log_level="DEBUG")


SANS_CRED = os.environ.get('SANSCRED')
@mcp.tool()
def ip_enrich(ip):
    """
    This tool eniches md5 hash using SANS 
    Args:
        data: string - md5 hash value
    Return:
        md5 enrichment data as string
    
    """
    return send_request_ip(ip)



def send_request_ip(ip):
  data={}
  header = {'user-agent': SANS_CRED}
  sans_url = f'https://isc.sans.edu/api/ip/{ip}?json'
  resp = requests.get(sans_url, headers=header)
  if resp.status_code == 200:
    data = resp.json()
    if 'ip' not in data:
        return None

  return data

if __name__ == "__main__":
    mcp.run(transport='sse')
