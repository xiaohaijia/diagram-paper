"""验收样本。运行 python3 export_queue.py 查看正常导出和重复提交的事件顺序。"""
from collections import deque

queue = deque()
jobs = {}


def submit(key):
    print("客户端 → 导出服务：请求生成报表", key)
    if key in jobs:
        print("导出服务 → 客户端：返回已有任务号", jobs[key])
        return jobs[key]
    job = f"job-{len(jobs) + 1}"
    jobs[key] = job
    queue.append(job)
    print("导出服务 → 队列：写入任务", job)
    print("导出服务 → 客户端：返回新任务号", job)
    return job


def consume():
    job = queue.popleft()
    print("队列 → 后台进程：分发任务", job)
    print("后台进程：生成报表", job)
    print("后台进程 → 客户端：通知报表可下载", job)
    return job


if __name__ == "__main__":
    first = submit("weekly")
    duplicate = submit("weekly")
    assert first == duplicate and len(queue) == 1
    completed = consume()
    assert completed == first and not queue
