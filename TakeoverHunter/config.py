# config.py

# HTTP Yanıtı Parmak İzleri (İkincil doğrulama yöntemi)
FINGERPRINTS = {
    "github.io": "there isn't a github pages site here",
    "herokuapp.com": "no such app",
    "s3.amazonaws.com": "nosuchbucket",
    "azurewebsites.net": "404 web site not found",
    "shopify.com": "sorry, this shop is currently unavailable",
    "tumblr.com": "there's nothing here",
    "wordpress.com": "do you want to register",
    "bitbucket.io": "repository not found",
    "surge.sh": "project not found",
    "netlify.app": "not found - request id"
}

# DNS CNAME Doğrulama Hedefleri (Birincil ve en güvenilir yöntem)
CNAME_TARGETS = [
    "github.io", "herokuapp.com", "s3.amazonaws.com", 
    "azurewebsites.net", "myshopify.com", "tumblr.com", 
    "wordpress.com", "bitbucket.io", "surge.sh", "netlify.app"
]

# Tarama Performans Ayarları
MAX_WORKERS = 25
TIMEOUT = 5
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"