# 实体关系图案例

## 部门与成员

成员必须隶属一个部门，部门可暂时没有成员。两者独立编号。

```mermaid
erDiagram
    direction LR
    DEPARTMENT ||..o{ MEMBER : 包含
```

## 图书借阅记录

每笔借阅有独立编号，关联一个读者和一本具体馆藏。册和读者都允许没有历史借阅。

```mermaid
erDiagram
    READER ||..o{ LOAN : 发起
    COPY ||..o{ LOAN : 对应
    LOAN {
        int id PK
        int reader_id FK
        int copy_id FK
        date due_date
    }
```

## 课程选修与档案

学员可有零或一份档案，选课由学员与课程共同标识。若还要展示成绩变更记录，可围绕选课实体单独展开。

```mermaid
erDiagram
    STUDENT ||..o| PROFILE : 拥有
    STUDENT ||--o{ ENROLLMENT : 选修
    COURSE ||--o{ ENROLLMENT : 接收
    STUDENT {
        int id PK
        string name
    }
    COURSE {
        int id PK
        string title
    }
    PROFILE {
        int id PK
        int student_id FK, UK
    }
    ENROLLMENT {
        int student_id PK, FK
        int course_id PK, FK
        date enrolled_on
    }
```
