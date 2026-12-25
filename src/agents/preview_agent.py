# AI Agent for generating asset previews for potential customers
# Uses image generation prompts

def generate_asset_preview(business_name: str, niche: str, city: str) -> dict:
    """
    Generate preview assets: logo mock, website mockup, ad creative.
    In production, call image gen API or Grok Imagine.
    """
    prompts = {
        "logo": f"Modern minimalist logo for {business_name}, {niche} business in {city}, clean vector style, professional",
        "website_mock": f"Homepage screenshot mockup of a premium website for {business_name}, local {niche} in {city}, mobile responsive, trust signals",
        "ad_creative": f"High converting Facebook/Google ad creative for {business_name}, {niche}, call to action"
    }
    # Stub: return prompts for external generation
    return {
        "status": "previews_ready",
        "prompts": prompts,
        "note": "Call generate_image or external API with these prompts"
    }

if __name__ == "__main__":
    print(generate_asset_preview("Joe's Plumbing", "plumbing", "Bakersfield"))
