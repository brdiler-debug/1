import anthropic
from company.cfo import CFO
from company.specialists.social_media import SocialMediaManager
from company.specialists.content_creator import ContentCreator
from company.specialists.visual_designer import VisualDesigner
from company.specialists.video_director import VideoDirector
from company.specialists.copywriter import Copywriter
from company.specialists.competitor import CompetitorAnalyst
from company.specialists.web_manager import WebManager
from company.specialists.cfo_agent import CFOAgent


def create_all(client: anthropic.Anthropic, cfo: CFO) -> dict:
    return {
        "social_media_manager": SocialMediaManager(client, cfo),
        "content_creator": ContentCreator(client, cfo),
        "visual_designer": VisualDesigner(client, cfo),
        "video_director": VideoDirector(client, cfo),
        "copywriter": Copywriter(client, cfo),
        "competitor_analyst": CompetitorAnalyst(client, cfo),
        "web_manager": WebManager(client, cfo),
        "cfo_agent": CFOAgent(client, cfo),
    }
