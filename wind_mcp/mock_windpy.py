
"""Mock WindPy module for testing without Wind terminal"""

class MockWindResult:
    def __init__(self, error_code=0, data=None, codes=None, fields=None, times=None):
        self.ErrorCode = error_code
        self.Data = data if data is not None else []
        self.Codes = codes if codes is not None else []
        self.Fields = fields if fields is not None else []
        self.Times = times if times is not None else []

def start():
    """Mock start function"""
    return 0

def isconnected():
    """Mock isconnected function - return True for testing"""
    return True

def wsd(codes, fields, beginTime, endTime, options=""):
    """Mock wsd function"""
    return MockWindResult(
        error_code=0,
        data=[[[1.0, 2.0, 3.0]]],
        codes=codes.split(',') if isinstance(codes, str) else codes,
        fields=fields.split(',') if isinstance(fields, str) else fields,
        times=["20240101", "20240102", "20240103"]
    )

def wss(codes, fields, options=""):
    """Mock wss function"""
    return MockWindResult(
        error_code=0,
        data=[[["测试股票", 10.5]]],
        codes=codes.split(',') if isinstance(codes, str) else codes,
        fields=fields.split(',') if isinstance(fields, str) else fields,
        times=[]
    )

def wses(codes, fields, beginTime, endTime, options=""):
    """Mock wses function"""
    return MockWindResult(
        error_code=0,
        data=[[[1.0]]],
        codes=codes.split(',') if isinstance(codes, str) else codes,
        fields=fields.split(',') if isinstance(fields, str) else fields,
        times=["20240101"]
    )

def tdays(beginTime, endTime, options=""):
    """Mock tdays function"""
    from datetime import datetime, timedelta
    start_date = datetime.strptime(beginTime.replace('-', ''), '%Y%m%d')
    end_date = datetime.strptime(endTime.replace('-', ''), '%Y%m%d')
    
    days = []
    current = start_date
    while current <= end_date:
        # 简单地假设所有工作日都是交易日
        if current.weekday() < 5:  # Monday=0, Friday=4
            days.append(current.strftime('%Y%m%d'))
        current += timedelta(days=1)
    
    return MockWindResult(
        error_code=0,
        data=[days],
        codes=[],
        fields=[],
        times=[]
    )

def tdaysoffset(offset, beginTime, options=""):
    """Mock tdaysoffset function"""
    from datetime import datetime, timedelta
    start_date = datetime.strptime(beginTime.replace('-', ''), '%Y%m%d')
    # 简单计算：假设每天都是交易日
    offset_date = start_date + timedelta(days=offset)
    return MockWindResult(
        error_code=0,
        data=[[offset_date.strftime('%Y%m%d')]],
        codes=[],
        fields=[],
        times=[]
    )

def tdayscount(beginTime, endTime, options=""):
    """Mock tdayscount function"""
    result = tdays(beginTime, endTime, options)
    count = len(result.Data[0]) if result.Data and result.Data[0] else 0
    return MockWindResult(
        error_code=0,
        data=[[count]],
        codes=[],
        fields=[],
        times=[]
    )

# Create mock w object
class MockW:
    start = start
    isconnected = isconnected
    wsd = wsd
    wss = wss
    wses = wses
    tdays = tdays
    tdaysoffset = tdaysoffset
    tdayscount = tdayscount

w = MockW()
