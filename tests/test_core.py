from datetime import datetime,timezone
import pytest
from pydantic import ValidationError
from ai_news_agent.models import RawItem
from ai_news_agent.dedupe import canonical,dedupe
def test_url(): assert canonical('https://example.com/a?utm_source=x')=='example.com/a'
def test_dedupe():
    x=RawItem(title='Model release',url='https://example.com/a',source='blog',published=datetime.now(timezone.utc),snippet='')
    assert len(dedupe([x,x]))==1
    assert len(dedupe([x,x.model_copy(update={'source':'social'})]))==2
def test_date():
    with pytest.raises(ValidationError): RawItem(title='Model release',url='https://example.com/a',source='blog',published=datetime.now(),snippet='')
