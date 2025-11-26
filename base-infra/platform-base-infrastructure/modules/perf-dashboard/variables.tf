variable "subdomain" {
  type    = string
}

variable "region" {
  type    = string
}

variable "remote_state_key" {
}

variable "remote_state_bucket" {
}

variable "root_domain" {
  type    = string
}

variable "eks_cluster" {
  type    = string
}

variable "audit_eks_cluster" {
  type    = string
}

variable "product_authorizer_warning_eval_periods" {
  type    = string
  default = "10"
}

variable "product_authorizer_warning_period" {
  type    = string
  default = "60"
}

variable "product_authorizer_warning_threshold" {
  type    = string
  default = "150"
}

variable "ses_bouncing_warning_eval_periods" {
  type    = string
  default = "1"
}

variable "ses_bouncing_warning_period" {
  type    = string
  default = "60"
}

variable "ses_bouncing_warning_threshold" {
  type    = string
  default = "0.05"
}

variable "ses_complaint_warning_eval_periods" {
  type    = string
  default = "1"
}

variable "ses_complaint_warning_period" {
  type    = string
  default = "60"
}

variable "ses_complaint_warning_threshold" {
  type    = string
  default = "0.001"
}

variable "product_authorizer_critical_eval_periods" {
  type    = string
  default = "10"
}

variable "product_authorizer_critical_period" {
  type    = string
  default = "60"
}

variable "product_authorizer_critical_threshold" {
  type    = string
  default = "200"
}

variable "ses_bouncing_critical_eval_periods" {
  type    = string
  default = "1"
}

variable "ses_bouncing_critical_period" {
  type    = string
  default = "60"
}

variable "ses_bouncing_critical_threshold" {
  type    = string
  default = "0.10"
}

variable "ses_complaint_critical_eval_periods" {
  type    = string
  default = "1"
}

variable "ses_complaint_critical_period" {
  type    = string
  default = "60"
}

variable "ses_complaint_critical_threshold" {
  type    = string
  default = "0.005"
}

variable "ses_critical_subscribe_list" {
  type    = string
  default = "ian.dai@roche.com"
}

variable "ses_warning_subscribe_list" {
  type    = string
  default = "ian.dai@roche.com"
}

variable "es_cluster_id" {
  type    = string
}

variable "core_services_asg" {
  type    = string
}

variable "druid_asg" {
  type    = string
}

variable "audit_asg" {
  type    = string
}

variable "keycloak_asg" {
  type    = string
}

variable "demo_asg" {
  type    = string
}

variable "redis_cluster1" {
  type    = string
}

variable "redis_cluster2" {
  type    = string
}

