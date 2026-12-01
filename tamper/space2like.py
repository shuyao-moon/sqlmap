from lib.core.enums import PRIORITY

__priority__ = PRIORITY.NORMAL

def dependencies():
    pass

def tamper(payload, **kwargs):
    """
    把空格替换成 MySQL 内联注释 /**/，并把比较用的 = 换成 LIKE。
    用途：绕过对空白字符和 = 做特征匹配的简易 WAF。
    """
    if not payload:
        return payload

    retVal = payload.replace(" ", "/**/")

    # 只替换独立的 =，避开 >= <= != <> 里的 =
    import re
    retVal = re.sub(r"(?<![<>!])=(?!=)", " LIKE ", retVal)

    return retVal
