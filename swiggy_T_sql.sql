create schema swiggy_project
drop table swiggy_schema .date;
drop schema swiggy_schema

select * from swiggy_project.date
drop table swiggy_project .date

--TSQL calling/count Tables---
select * from swiggy_project.dim_date
select count(*) from swiggy_project.dim_date

select * from swiggy_project.dim_dish
select count(*) from swiggy_project.dim_dish

select * from swiggy_project.dim_location
select count(*) from swiggy_project.dim_location

select * from swiggy_project.dim_restaurant
select count(*) from swiggy_project.dim_restaurant

select * from swiggy_project.fact_orders
select count(*) from swiggy_project.fact_orders


--Alter Date in dimdate--
Alter table swiggy_project.dim_date
add order_date_new Date

--Updating date --
UPDATE swiggy_project.dim_date
SET order_date_new = COALESCE(          --- COALESCE -its if and else condition                                                                             
    TRY_CONVERT(date, order_date, 101), -- Handles '3/4/2025' (Slashes)
    TRY_CONVERT(date, order_date, 5)    -- Handles '29-06-25' (Hyphens)
);

--To check null values--
select * from swiggy_project.dim_date
where order_date_new is NULL

---

