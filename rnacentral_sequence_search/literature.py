import aiohttp
import logging

logger = logging.getLogger('rna_search')

async def fetch_rna_description(rna_id: str) -> str:
    """Core logic for getting a literature summary description of an RNA sequence."""
    try:
        url = "https://rnacentral.org/api/v1/litsumm/"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params={"urs": rna_id}) as response:
                logger.debug(f"Request URL: {url}?urs={rna_id}")
                response.raise_for_status()
                data = await response.json()
                results = data.get("results") or []
                if not results:
                    return "No description available"
                return results[0].get("summary") or "No description available"
    except Exception as e:
        logger.error(f"Error in fetch_rna_description: {e}")
        return f"Error querying RNAcentral API: {str(e)}"
