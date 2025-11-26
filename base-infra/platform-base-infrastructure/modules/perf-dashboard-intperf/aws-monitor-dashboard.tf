provider "aws" {
  region = var.region
}

terraform {
  backend "s3" {
  }
}

resource "aws_cloudwatch_dashboard" "main" {
  dashboard_name = "Platform-Monitor-${var.subdomain}"

  dashboard_body = <<EOF
{
    "widgets": [
        {
            "height": 6,
            "width": 6,
            "y": 0,
            "x": 6,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "ContainerInsights", "pod_memory_utilization", "ClusterName", "${var.eks_cluster}", "Service", "app-registry", "Namespace", "${var.eks_cluster}" ],
                    [ "...", "auth", ".", "." ],
                    [ "...", "roles", ".", "." ],
                    [ "...", "tenants", ".", "." ],
                    [ "...", "tenantmetaserv", ".", "." ],
                    [ "...", "notificationserv", ".", "." ],
                    [ "...", "audit-integration", ".", "." ],
                    [ "...", "event-search", ".", "." ],
                    [ "...", "email-service", ".", "." ],
                    [ "...", "platform-notification", ".", "." ],
                    [ "...", "platform-notification-consumer", ".", "." ],
                    [ "...", "${var.subdomain}-audit", ".", "platform-audit-async", ".", "." ],
                    [ "...", "${var.subdomain}", ".", "analytics", ".", "." ],
                    [ "...", "license-audit-integration", ".", "license" ],
                    [ "...", "license-service", ".", "." ]
                ],
                "view": "timeSeries",
                "stacked": true,
                "region": "${var.region}",
                "period": 300,
                "title": "Platform Service EKS Pod Memory",
                "stat": "Average"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 0,
            "x": 0,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "ContainerInsights", "pod_cpu_utilization", "ClusterName", "${var.eks_cluster}", "Service", "app-registry", "Namespace", "${var.eks_cluster}", { "yAxis": "left" } ],
                    [ "...", "auth", ".", ".", { "yAxis": "left" } ],
                    [ "...", "roles", ".", ".", { "yAxis": "left" } ],
                    [ "...", "tenants", ".", ".", { "yAxis": "left" } ],
                    [ "...", "tenantmetaserv", ".", ".", { "yAxis": "left" } ],
                    [ "...", "notificationserv", ".", ".", { "yAxis": "left" } ],
                    [ "...", "audit-integration", ".", ".", { "yAxis": "left" } ],
                    [ "...", "event-search", ".", ".", { "yAxis": "left" } ],
                    [ "...", "email-service", ".", ".", { "yAxis": "left" } ],
                    [ "...", "platform-notification", ".", ".", { "yAxis": "left" } ],
                    [ "...", "platform-notification-consumer", ".", ".", { "yAxis": "left" } ],
                    [ "...", "${var.subdomain}-audit", ".", "platform-audit-async", ".", "." ],
                    [ "...", "${var.subdomain}", ".", "analytics", ".", "." ],
                    [ "...", "license-audit-integration", ".", "license" ],
                    [ "...", "license-service", ".", ".", { "yAxis": "left" } ]
                ],
                "view": "timeSeries",
                "stacked": true,
                "region": "${var.region}",
                "title": "Platform Service EKS Pod CPU",
                "period": 300,
                "stat": "Average"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 0,
            "x": 18,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/EC2", "CPUUtilization", "AutoScalingGroupName", "${var.core_services_asg}" ],
                    [ "AWS/AutoScaling", "GroupTotalInstances", ".", ".", { "yAxis": "right" } ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Platform Service EKS Instances/CPU",
                "period": 300,
                "stat": "Average",
                "yAxis": {
                    "left": {
                        "min": 0,
                        "showUnits": true
                    },
                    "right": {
                        "showUnits": false,
                        "label": "Instances"
                    }
                }
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 6,
            "x": 6,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/RDS", "DatabaseConnections", "Role", "WRITER", "DBClusterIdentifier", "${var.subdomain}-platform-core-services-cluster" ],
                    [ "...", "READER", ".", "." ],
                    [ "...", "WRITER", ".", "${var.subdomain}-astack-platform-auditdbpostgres" ],
                    [ "...", "READER", ".", "." ],
                    [ ".", "BufferCacheHitRatio", ".", "WRITER", ".", "${var.subdomain}-platform-core-services-cluster", { "region": "${var.region}" } ],
                    [ ".", "CommitLatency", ".", ".", ".", ".", { "region": "${var.region}" } ],
                    [ ".", "CommitThroughput", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BufferCacheHitRatio", ".", ".", ".", "${var.subdomain}-astack-platform-auditdbpostgres", { "region": "${var.region}" } ],
                    [ ".", "CommitLatency", ".", ".", ".", ".", { "region": "${var.region}" } ],
                    [ ".", "CommitThroughput", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Platform Service DB Connection/Throughput/BufferHitRatio",
                "period": 300,
                "stat": "Average"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 6,
            "x": 0,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/RDS", "CPUUtilization", "Role", "WRITER", "DBClusterIdentifier", "${var.subdomain}-platform-core-services-cluster" ],
                    [ "...", "READER", ".", "." ],
                    [ "...", "WRITER", ".", "${var.subdomain}-astack-platform-auditdbpostgres" ],
                    [ "...", "READER", ".", "." ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Platform Service DB CPU",
                "period": 300,
                "stat": "Average"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 6,
            "x": 18,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/DynamoDB", "ProvisionedReadCapacityUnits", "TableName", "${var.subdomain}.app_registry" ],
                    [ ".", "ConsumedReadCapacityUnits", ".", ".", { "yAxis": "right", "stat": "Sum" } ],
                    [ ".", "ProvisionedReadCapacityUnits", ".", "${var.subdomain}.tenantMetaServ" ],
                    [ ".", "ConsumedReadCapacityUnits", ".", ".", { "yAxis": "right", "stat": "Sum" } ],
                    [ ".", "ProvisionedReadCapacityUnits", ".", ".", "GlobalSecondaryIndexName", "appAlias_inToken-tenantId-index" ],
                    [ ".", "ConsumedReadCapacityUnits", ".", ".", ".", ".", { "yAxis": "right", "stat": "Sum" } ],
                    [ ".", "ProvisionedReadCapacityUnits", ".", "${var.subdomain}.oidc_blacklist_token" ],
                    [ ".", "ConsumedReadCapacityUnits", ".", ".", { "yAxis": "right", "stat": "Sum" } ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Platform Service DynamoDB",
                "period": 300,
                "stat": "Average"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 12,
            "x": 18,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/SQS", "NumberOfMessagesSent", "QueueName", "${var.subdomain}-platform-audit" ],
                    [ ".", "NumberOfMessagesReceived", ".", "." ],
                    [ ".", "ApproximateNumberOfMessagesVisible", ".", "." ],
                    [ "...", "${var.subdomain}-platform-audit-dlq" ],
                    [ ".", "NumberOfMessagesSent", ".", "${var.subdomain}-audit-bulk-export" ],
                    [ ".", "NumberOfMessagesReceived", ".", "." ],
                    [ ".", "ApproximateNumberOfMessagesVisible", ".", "." ],
                    [ "...", "${var.subdomain}-audit-bulk-export-dlq" ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Audit 2.0 SQS",
                "period": 60,
                "stat": "Sum"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 18,
            "x": 0,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "ContainerInsights", "pod_cpu_utilization", "ClusterName", "${var.subdomain}-demo", "Service", "helloworld", "Namespace", "${var.subdomain}demo" ],
                    [ ".", "pod_memory_utilization", ".", ".", ".", ".", ".", "." ],
                    [ ".", "service_number_of_running_pods", ".", ".", ".", ".", ".", "." ],
                    [ "AWS/EC2", "CPUUtilization", "AutoScalingGroupName", "${var.demo_asg}" ],
                    [ "AWS/AutoScaling", "GroupTotalInstances", ".", "." ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Helloworld EKS Instances/Pod CPU/Memory",
                "period": 300,
                "stat": "Average"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 12,
            "x": 0,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/ElastiCache", "CPUUtilization", "CacheClusterId", "${var.redis_cluster1}", "CacheNodeId", "0001" ],
                    [ ".", "EngineCPUUtilization", ".", ".", ".", "." ],
                    [ ".", "DatabaseMemoryUsagePercentage", ".", "." ],
                    [ ".", "CacheHitRate", ".", ".", "CacheNodeId", "0001" ],
                    [ ".", "CPUUtilization", ".", "${var.redis_cluster2}", ".", "." ],
                    [ ".", "EngineCPUUtilization", ".", ".", ".", "." ],
                    [ ".", "DatabaseMemoryUsagePercentage", ".", "." ],
                    [ ".", "CacheHitRate", ".", ".", "CacheNodeId", "0001" ],
                    [ ".", "CurrConnections", ".", "${var.redis_cluster1}", ".", ".", { "yAxis": "right" } ],
                    [ ".", "NewConnections", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "NetworkBytesIn", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "NetworkBytesOut", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "CurrConnections", ".", "${var.redis_cluster2}", ".", ".", { "yAxis": "right" } ],
                    [ ".", "NewConnections", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "NetworkBytesIn", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "NetworkBytesOut", ".", ".", ".", ".", { "yAxis": "right" } ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Redis",
                "period": 60,
                "stat": "Sum"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 12,
            "x": 6,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/SQS", "NumberOfMessagesSent", "QueueName", "${var.eks_cluster}-platform-audit-integration" ],
                    [ ".", "NumberOfMessagesReceived", ".", "." ],
                    [ ".", "ApproximateNumberOfMessagesVisible", ".", "." ],
                    [ "...", "${var.eks_cluster}-platform-audit-integration-dlq" ],
                    [ ".", "NumberOfMessagesSent", ".", "${var.eks_cluster}-license-audit-integration-service" ],
                    [ ".", "NumberOfMessagesReceived", ".", "." ],
                    [ ".", "ApproximateNumberOfMessagesVisible", ".", "." ],
                    [ "...", "${var.eks_cluster}-license-audit-integration-service-dlq" ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Audit Int SQS",
                "period": 60,
                "stat": "Sum"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 12,
            "x": 12,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "ContainerInsights", "pod_cpu_utilization", "ClusterName", "${var.audit_eks_cluster}", "Service", "platform-audit", "Namespace", "${var.eks_cluster}" ],
                    [ ".", "pod_memory_utilization", ".", ".", ".", ".", ".", "." ],
                    [ ".", "service_number_of_running_pods", ".", ".", ".", ".", ".", "." ],
                    [ ".", "pod_cpu_utilization", ".", ".", ".", "platform-audit-async", ".", "." ],
                    [ ".", "pod_memory_utilization", ".", ".", ".", ".", ".", "." ],
                    [ ".", "service_number_of_running_pods", ".", ".", ".", ".", ".", "." ],
                    [ "AWS/EC2", "CPUUtilization", "AutoScalingGroupName", "${var.audit_asg}" ],
                    [ "AWS/AutoScaling", "GroupTotalInstances", ".", "." ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "period": 300,
                "title": "Audit 2.0 EKS Pod/Instance CPU/Memory/Pods",
                "stat": "Average"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 0,
            "x": 12,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "ContainerInsights", "service_number_of_running_pods", "ClusterName", "${var.eks_cluster}", "Service", "app-registry", "Namespace", "${var.eks_cluster}" ],
                    [ "...", "auth", ".", "." ],
                    [ "...", "roles", ".", "." ],
                    [ "...", "tenants", ".", "." ],
                    [ "...", "tenantmetaserv", ".", "." ],
                    [ "...", "notificationserv", ".", "." ],
                    [ "...", "audit-integration", ".", "." ],
                    [ "...", "event-search", ".", "." ],
                    [ "...", "email-service", ".", "." ],
                    [ "...", "platform-notification", ".", "." ],
                    [ "...", "platform-notification-consumer", ".", "." ],
                    [ "...", "${var.subdomain}-audit", ".", "platform-audit-async", ".", "." ],
                    [ "...", "${var.subdomain}", ".", "analytics", ".", "." ],
                    [ "...", "license-audit-integration", ".", "license" ],
                    [ "...", "license-service", ".", "." ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "period": 300,
                "title": "Platform Service EKS Pod Number",
                "stat": "Average"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 6,
            "x": 12,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/RDS", "FreeableMemory", "Role", "WRITER", "DBClusterIdentifier", "${var.subdomain}-platform-core-services-cluster" ],
                    [ "...", "READER", ".", "." ],
                    [ "...", "WRITER", ".", "${var.subdomain}-astack-platform-auditdbpostgres" ],
                    [ "...", "READER", ".", "." ],
                    [ ".", "VolumeBytesUsed", "DBClusterIdentifier", "${var.subdomain}-platform-core-services-cluster", { "yAxis": "right" } ],
                    [ "...", "${var.subdomain}-astack-platform-auditdbpostgres", { "yAxis": "right" } ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Platform Service DB FreeableMemory/Size",
                "period": 300,
                "stat": "Average"
            }
        },
        {
            "type": "metric",
            "x": 18,
            "y": 18,
            "width": 6,
            "height": 6,
            "properties": {
                "metrics": [
                    [ "AWS/RDS", "CPUUtilization", "DBClusterIdentifier", "${var.subdomain}-keycloak-keycloak-main", { "region": "${var.region}", "period": 300 } ],
                    [ ".", "CommitThroughput", ".", ".", { "region": "${var.region}" } ],
                    [ ".", "CommitLatency", ".", ".", { "region": "${var.region}" } ],
                    [ ".", "DatabaseConnections", ".", ".", { "region": "${var.region}", "period": 300 } ],
                    [ ".", "BufferCacheHitRatio", ".", ".", { "region": "${var.region}" } ],
                    [ ".", "VolumeBytesUsed", ".", ".", { "region": "${var.region}", "period": 300, "yAxis": "right" } ],
                    [ ".", "FreeableMemory", ".", ".", { "region": "${var.region}", "yAxis": "right" } ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Keycloak DB CPU Utilization/Connections/Size",
                "period": 60,
                "stat": "Average"
            }
        },      
        {           
            "type": "metric",
            "x": 12,
            "y": 18,
            "width": 6,
            "height": 6,
            "properties": {
                "metrics": [
                    [ "ContainerInsights", "pod_cpu_utilization", "ClusterName", "${var.subdomain}", "Service", "keycloak-patient-service", "Namespace", "${var.subdomain}-keycloak", { "region": "${var.region}" } ],
                    [ "...", "keycloak-patient-discovery", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "keycloak-operator", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "invite-service", ".", ".", { "region": "${var.region}" } ],
                    [ ".", "pod_memory_utilization", ".", ".", ".", "keycloak-patient-service", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "keycloak-patient-discovery", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "keycloak-operator", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "invite-service", ".", ".", { "region": "${var.region}" } ],
                    [ ".", "service_number_of_running_pods", ".", ".", ".", "keycloak-patient-service", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],      
                    [ "...", "keycloak-patient-discovery", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ "...", "keycloak-operator", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ "...", "invite-service", ".", ".", { "region": "${var.region}", "yAxis": "right" } ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "title": "Patient Auth Pod CPU/Memory Utilization and Number of Pods",
                "period": 300,
                "stat": "Average"
            }       
        },
        {
            "height": 6,
            "width": 6,
            "y": 18,
            "x": 6,
            "type": "metric",
            "properties": {
                "view": "timeSeries",
                "stacked": false,
                "metrics": [
                    [ "ContainerInsights", "service_number_of_running_pods", "ClusterName", "${var.eks_cluster}", "Service", "istio-ingressgateway", "Namespace", "istio-system" ],
                    [ "...", "istio-ingressgateway-privatelink", ".", "." ],
                    [ ".", "pod_cpu_utilization", ".", ".", ".", "istio-ingressgateway", ".", "." ],
                    [ "...", "istio-ingressgateway-privatelink", ".", "." ],
                    [ ".", "pod_memory_utilization", ".", ".", ".", "istio-ingressgateway", ".", "." ],
                    [ "...", "istio-ingressgateway-privatelink", ".", "." ]
                ],
                "region": "${var.region}",
                "title": "Istio CPU, Memory and Pod Number",
                "period": 300
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 24,
            "x": 0,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/ES", "SearchRate", "DomainName", "${var.subdomain}-user-analytics", "ClientId", "${var.es_cluster_id}" ],
                    [ ".", "IndexingRate", ".", ".", ".", "." ],
                    [ ".", "Nodes", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "CPUUtilization", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "SearchLatency", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "IndexingLatency", ".", ".", ".", ".", { "yAxis": "right" } ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "period": 300,
                "title": "ES/Open Search Service",
                "stat": "Average"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 24,
            "x": 6,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/Kafka", "BytesInPerSec", "Cluster Name", "${var.subdomain}-platform-msk", "Broker ID", "1", "Topic", "platform-notifications-topic" ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", "." ],
                    [ "...", "navify.users.login" ],
                    [ ".", "BytesInPerSec", ".", ".", ".", "2", ".", "." ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", "." ],
                    [ "...", "platform-notifications-topic" ],
                    [ ".", "BytesInPerSec", ".", ".", ".", "3", ".", "navify.users.login" ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", "." ],
                    [ ".", "BytesInPerSec", ".", ".", ".", ".", ".", "platform-notifications-topic" ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", "." ],
                    [ ".", "BytesInPerSec", ".", ".", ".", "1", ".", "${var.subdomain}-navify.notification-dispatch.subscriber", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", ".", ".", "${var.subdomain}-navify.notification-dispatch.tenant", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", ".", ".", "${var.subdomain}-navify.notification-dispatch.topic", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", ".", ".", "${var.subdomain}-navify.notification-dispatch.bulk", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", "2", ".", "${var.subdomain}-navify.notification-dispatch.subscriber", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", ".", ".", "${var.subdomain}-navify.notification-dispatch.tenant", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", ".", ".", "${var.subdomain}-navify.notification-dispatch.topic", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", ".", ".", "${var.subdomain}-navify.notification-dispatch.bulk", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", "3", ".", "${var.subdomain}-navify.notification-dispatch.subscriber", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", ".", ".", "${var.subdomain}-navify.notification-dispatch.tenant", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", ".", ".", "${var.subdomain}-navify.notification-dispatch.topic", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ ".", "BytesInPerSec", ".", ".", ".", ".", ".", "${var.subdomain}-navify.notification-dispatch.bulk", { "region": "us-west-2", "yAxis": "right" } ],
                    [ ".", "BytesOutPerSec", ".", ".", ".", ".", ".", ".", { "region": "${var.region}", "yAxis": "right" } ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "period": 300,
                "title": "Kafka Bytes In/Out Per Second",
                "stat": "Average"
            }
        },
        {
            "type": "metric",
            "x": 18,
            "y": 24,
            "width": 6,
            "height": 6,
            "properties": {
                "metrics": [
                    [ "ContainerInsights", "pod_cpu_utilization", "ClusterName", "${var.subdomain}", "Service", "platform-novu-mongodb-headless", "Namespace", "${var.subdomain}", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-mongodb-arbiter-headless", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-redis-master", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-redis-replicas", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-redis-headless", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-worker", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-api", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-web", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-ws", ".", ".", { "region": "${var.region}" } ],
                    [ ".", "pod_memory_utilization", ".", ".", ".", "platform-novu-mongodb-headless", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-mongodb-arbiter-headless", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-redis-master", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-redis-replicas", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-redis-headless", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-worker", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-api", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-web", ".", ".", { "region": "${var.region}" } ],
                    [ "...", "platform-novu-ws", ".", ".", { "region": "${var.region}" } ],
                    [ ".", "service_number_of_running_pods", ".", ".", ".", "platform-novu-mongodb-headless", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ "...", "platform-novu-mongodb-arbiter-headless", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ "...", "platform-novu-redis-master", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ "...", "platform-novu-redis-replicas", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ "...", "platform-novu-redis-headless", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ "...", "platform-novu-worker", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ "...", "platform-novu-api", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ "...", "platform-novu-web", ".", ".", { "region": "${var.region}", "yAxis": "right" } ],
                    [ "...", "platform-novu-ws", ".", ".", { "region": "${var.region}", "yAxis": "right" } ]
                ],
                "view": "timeSeries",
                "stacked": false,
                "region": "${var.region}",
                "period": 300,
                "title": "Novu CPU, Memory, Pod Number and DB",
                "stat": "Average"
            }
        },
        {
            "height": 6,
            "width": 6,
            "y": 24,
            "x": 12,
            "type": "metric",
            "properties": {
                "view": "timeSeries",
                "stacked": false,
                "metrics": [
                    [ "AWS/Kafka", "MessagesInPerSec", "Cluster Name", "${var.subdomain}-platform-msk", "Broker ID", "1" ],
                    [ "...", "2" ],
                    [ "...", "3" ],
                    [ ".", "ProduceTotalTimeMsMean", ".", ".", ".", "1" ],
                    [ "...", "2" ],
                    [ "...", "3" ],
                    [ ".", "CpuSystem", ".", ".", ".", "1", { "yAxis": "right" } ],
                    [ ".", "CpuUser", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "CpuSystem", ".", ".", ".", "2", { "yAxis": "right" } ],
                    [ ".", "CpuUser", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "CpuSystem", ".", ".", ".", "3", { "yAxis": "right" } ],
                    [ ".", "CpuUser", ".", ".", ".", ".", { "yAxis": "right" } ],
                    [ ".", "SumOffsetLag", "Consumer Group", "${var.subdomain}-navify.notification.consumer.groupId", "Cluster Name", "${var.subdomain}-platform-msk", "Topic", "${var.subdomain}-navify.notification-dispatch.subscriber", { "region": "${var.region}" } ],
                    [ "...", "${var.subdomain}-navify.notification-dispatch.topic", { "region": "${var.region}" } ],
                    [ "...", "${var.subdomain}-navify.notification-dispatch.bulk", { "region": "${var.region}" } ],
                    [ ".", "SumOffsetLag", "Consumer Group", "${var.subdomain}-navify.notification.tenant.consumer.groupId", "Cluster Name", "${var.subdomain}-platform-msk", "Topic", "${var.subdomain}-navify.notification-dispatch.tenant", { "region": "${var.region}" } ]
                ],
                "region": "${var.region}",
                "period": 300,
                "title": "Kafka Messages In Per Sec, Produce Total Time and CPU"
            }
        },
        {
            "height": 2,
            "width": 6,
            "y": 30,
            "x": 0,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/ApiGateway", "Latency", "ApiName", "${var.subdomain}-np-platform-product-apis" ],
                    [ ".", "Count", ".", ".", { "period": 60, "stat": "Sum" } ],
                    [ ".", "5XXError", ".", "." ],
                    [ ".", "4XXError", ".", "." ]
                ],
                "view": "singleValue",
                "region": "${var.region}",
                "period": 60,
                "stat": "Average",
                "title": "Platform OptionA API GW",
                "setPeriodToTimeRange": true
            }
        },
        {
            "height": 4,
            "width": 6,
            "y": 32,
            "x": 0,
            "type": "metric",
            "properties": {
                "view": "timeSeries",
                "stacked": false,
                "metrics": [
                    [ "AWS/ApiGateway", "Latency", "ApiName", "${var.subdomain}-np-platform-product-apis", { "period": 60 } ],
                    [ ".", "Count", ".", ".", { "stat": "Sum", "period": 60, "yAxis": "right" } ]
                ],
                "region": "${var.region}",
                "title": "Platform OptionA API GW"
            }
        },
        {
            "height": 2,
            "width": 6,
            "y": 30,
            "x": 12,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/Lambda", "Duration", "FunctionName", "${var.subdomain}-product-authorizer" ],
                    [ ".", "Invocations", ".", ".", { "period": 60, "stat": "Sum" } ],
                    [ ".", "Errors", ".", "." ],
                    [ "AWS/Lambda", "Duration", "FunctionName", "${var.subdomain}-platform-authorizer" ],
                    [ ".", "Invocations", ".", ".", { "period": 60, "stat": "Sum" } ],
                    [ ".", "Errors", ".", "." ]
                ],
                "view": "singleValue",
                "region": "${var.region}",
                "period": 60,
                "stat": "Average",
                "title": "Product&Platform Authorizer Lambda",
                "setPeriodToTimeRange": true
            }
        },
        {
            "height": 4,
            "width": 6,
            "y": 32,
            "x": 12,
            "type": "metric",
            "properties": {
                "view": "timeSeries",
                "stacked": false,
                "metrics": [
                    [ "AWS/Lambda", "Duration", "FunctionName", "${var.subdomain}-product-authorizer", { "period": 60 } ],
                    [ "...", "${var.subdomain}-platform-authorizer", { "period": 60 } ],
                    [ ".", "Invocations", ".", "${var.subdomain}-product-authorizer", { "stat": "Sum", "period": 60, "yAxis": "right" } ],
                    [ "...", "${var.subdomain}-platform-authorizer", { "stat": "Sum", "period": 60, "yAxis": "right" } ]
                ],
                "region": "${var.region}",
                "title": "Product&Platform Authorizer Lambda"
            }
        },
        {
            "height": 2,
            "width": 6,
            "y": 30,
            "x": 6,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/Lambda", "Duration", "FunctionName", "${var.subdomain}-apigw-login-v2-lambda" ],
                    [ ".", "Invocations", ".", ".", { "stat": "Sum", "period": 60 } ],
                    [ ".", "Errors", ".", "." ]
                ],
                "view": "singleValue",
                "region": "${var.region}",
                "title": "Login Lambda",
                "period": 60,
                "stat": "Average",
                "setPeriodToTimeRange": true
            }
        },
        {
            "height": 4,
            "width": 6,
            "y": 32,
            "x": 6,
            "type": "metric",
            "properties": {
                "view": "timeSeries",
                "stacked": false,
                "metrics": [
                    [ "AWS/Lambda", "Duration", "FunctionName", "${var.subdomain}-apigw-login-v2-lambda", { "period": 60 } ],
                    [ ".", "Invocations", ".", ".", { "stat": "Sum", "period": 60, "yAxis": "right" } ]
                ],
                "region": "${var.region}",
                "title": "Login Lambda"
            }
        },
        {
            "height": 2,
            "width": 6,
            "y": 30,
            "x": 18,
            "type": "metric",
            "properties": {
                "metrics": [
                    [ "AWS/Lambda", "Duration", "FunctionName", "${var.subdomain}-audit-ingest-lambda" ],
                    [ ".", "Invocations", ".", ".", { "stat": "Sum", "period": 60 } ],
                    [ ".", "Errors", ".", "." ],
                    [ "AWS/Lambda", "Duration", "FunctionName", "${var.subdomain}-audit-subscriber-lambda" ],
                    [ ".", "Invocations", ".", ".", { "stat": "Sum", "period": 60 } ],
                    [ ".", "Errors", ".", "." ]
                ],
                "view": "singleValue",
                "region": "${var.region}",
                "title": "Audit Ingest&Subscriber Lambda",
                "period": 60,
                "stat": "Average",
                "setPeriodToTimeRange": true
            }
        },
        {
            "height": 4,
            "width": 6,
            "y": 32,
            "x": 18,
            "type": "metric",
            "properties": {
                "view": "timeSeries",
                "stacked": false,
                "metrics": [
                    [ "AWS/Lambda", "Duration", "FunctionName", "${var.subdomain}-audit-ingest-lambda", { "period": 60 } ],
                    [ "...", "${var.subdomain}-audit-subscriber-lambda", { "period": 60 } ],
                    [ ".", "Invocations", ".", "${var.subdomain}-audit-ingest-lambda", { "stat": "Sum", "period": 60, "yAxis": "right" } ],
                    [ "...", "${var.subdomain}-audit-subscriber-lambda", { "stat": "Sum", "period": 60, "yAxis": "right" } ]
                ],
                "region": "${var.region}",
                "title": "Audit Ingest&Subscriber Lambda"
            }
        }
    ]
}
EOF
}

resource "aws_sns_topic" "sns_warning_topic" {
  name = "Platform_Performance_Warning_Topic"
}

resource "aws_sns_topic_policy" "sns_warning_topic_policy" {
  arn = aws_sns_topic.sns_warning_topic.arn

  policy = data.aws_iam_policy_document.sns_warning_topic_policy.json
}

resource "aws_sns_topic" "sns_critical_topic" {
  name = "Platform_Performance_Critical_Topic"
}

resource "aws_sns_topic_policy" "sns_critical_topic_policy" {
  arn = aws_sns_topic.sns_critical_topic.arn

  policy = data.aws_iam_policy_document.sns_critical_topic_policy.json
}

data "aws_iam_policy_document" "sns_warning_topic_policy" {
  policy_id = "__default_policy_ID"

  statement {
    actions = [
      "SNS:Subscribe",
      "SNS:SetTopicAttributes",
      "SNS:RemovePermission",
      "SNS:Receive",
      "SNS:Publish",
      "SNS:ListSubscriptionsByTopic",
      "SNS:GetTopicAttributes",
      "SNS:DeleteTopic",
      "SNS:AddPermission",
    ]

    effect = "Allow"

    principals {
      type        = "AWS"
      identifiers = ["*"]
    }

    resources = [
      aws_sns_topic.sns_warning_topic.arn,
    ]

    sid = "__default_statement_ID"
  }
}

data "aws_iam_policy_document" "sns_critical_topic_policy" {
  policy_id = "__default_policy_ID"

  statement {
    actions = [
      "SNS:Subscribe",
      "SNS:SetTopicAttributes",
      "SNS:RemovePermission",
      "SNS:Receive",
      "SNS:Publish",
      "SNS:ListSubscriptionsByTopic",
      "SNS:GetTopicAttributes",
      "SNS:DeleteTopic",
      "SNS:AddPermission",
    ]

    effect = "Allow"

    principals {
      type        = "AWS"
      identifiers = ["*"]
    }

    resources = [
      aws_sns_topic.sns_critical_topic.arn,
    ]

    sid = "__default_statement_ID"
  }
}

resource "aws_cloudwatch_metric_alarm" "product_authorizer_150_warning" {
  alarm_name                = "${var.subdomain}_product_authorizer_150_warning"
  comparison_operator       = "GreaterThanOrEqualToThreshold"
  evaluation_periods        = "${var.product_authorizer_warning_eval_periods}"
  dimensions = {
    FunctionName            = "${var.subdomain}-product-authorizer"
  }
  metric_name               = "Duration"
  namespace                 = "AWS/Lambda"
  period                    = "${var.product_authorizer_warning_period}"
  statistic                 = "Average"
  threshold                 = "${var.product_authorizer_warning_threshold}"
  alarm_description         = "This metric monitors when product authorizer reaches 150ms"
  insufficient_data_actions = []
  alarm_actions             = [aws_sns_topic.sns_warning_topic.arn]
}

resource "aws_cloudwatch_metric_alarm" "product_authorizer_150_critical" {
  alarm_name                = "${var.subdomain}_product_authorizer_150_critical"
  comparison_operator       = "GreaterThanOrEqualToThreshold"
  evaluation_periods        = "${var.product_authorizer_critical_eval_periods}"
  dimensions = {
    FunctionName            = "${var.subdomain}-product-authorizer"
  }
  metric_name               = "Duration"
  namespace                 = "AWS/Lambda"
  period                    = "${var.product_authorizer_critical_period}"
  statistic                 = "Average"
  threshold                 = "${var.product_authorizer_critical_threshold}"
  alarm_description         = "This metric monitors when product authorizer is greater than 150ms"
  insufficient_data_actions = []
  alarm_actions             = [aws_sns_topic.sns_critical_topic.arn]
}

resource "aws_cloudwatch_metric_alarm" "ses_bouncing_warning" {
  alarm_name                = "${var.subdomain}_ses_bouncing_warning"
  comparison_operator       = "GreaterThanThreshold"
  evaluation_periods        = "${var.ses_bouncing_warning_eval_periods}"
  dimensions                = {}
  metric_name               = "Reputation.BounceRate"
  namespace                 = "AWS/SES"
  period                    = "${var.ses_bouncing_warning_period}"
  statistic                 = "Average"
  threshold                 = "${var.ses_bouncing_warning_threshold}"
  alarm_description         = "This metric monitors aws ses email bouncing rate warning"
  insufficient_data_actions = []
  alarm_actions             = [aws_sns_topic.sns_warning_topic.arn]
}

resource "aws_cloudwatch_metric_alarm" "ses_bouncing_critical" {
  alarm_name                = "${var.subdomain}_ses_bouncing_critical"
  comparison_operator       = "GreaterThanThreshold"
  evaluation_periods        = "${var.ses_bouncing_critical_eval_periods}"
  dimensions                = {}
  metric_name               = "Reputation.BounceRate"
  namespace                 = "AWS/SES"
  period                    = "${var.ses_bouncing_critical_period}"
  statistic                 = "Average"
  threshold                 = "${var.ses_bouncing_critical_threshold}"
  alarm_description         = "This metric monitors aws ses email bouncing rate critical"
  insufficient_data_actions = []
  alarm_actions             = [aws_sns_topic.sns_critical_topic.arn]
}

resource "aws_cloudwatch_metric_alarm" "ses_complaint_warning" {
  alarm_name                = "${var.subdomain}_ses_complaint_warning"
  comparison_operator       = "GreaterThanThreshold"
  evaluation_periods        = "${var.ses_complaint_warning_eval_periods}"
  dimensions                = {}
  metric_name               = "Reputation.ComplaintRate"
  namespace                 = "AWS/SES"
  period                    = "${var.ses_complaint_warning_period}"
  statistic                 = "Average"
  threshold                 = "${var.ses_complaint_warning_threshold}"
  alarm_description         = "This metric monitors aws ses email complaint rate warning"
  insufficient_data_actions = []
  alarm_actions             = [aws_sns_topic.sns_warning_topic.arn]
}

resource "aws_cloudwatch_metric_alarm" "ses_complaint_critical" {
  alarm_name                = "${var.subdomain}_ses_complaint_critical"
  comparison_operator       = "GreaterThanThreshold"
  evaluation_periods        = "${var.ses_complaint_critical_eval_periods}"
  dimensions                = {}
  metric_name               = "Reputation.ComplaintRate"
  namespace                 = "AWS/SES"
  period                    = "${var.ses_complaint_critical_period}"
  statistic                 = "Average"
  threshold                 = "${var.ses_complaint_critical_threshold}"
  alarm_description         = "This metric monitors aws ses email complaint rate critical"
  insufficient_data_actions = []
  alarm_actions             = [aws_sns_topic.sns_critical_topic.arn]
}

# subscribe sns topic
resource "null_resource" "execWarning" {

  triggers = {
    warning_list = "${var.ses_warning_subscribe_list}"
  }

  provisioner "local-exec" {
    command = "python3 ../perf-dashboard/subscribe.py --deployment_group Astack --rochestack ${var.subdomain} --aws-region ${var.region} --aws-account ${var.es_cluster_id} --warning_subscribe_list ${var.ses_warning_subscribe_list}"

  }
}

resource "null_resource" "execCritical" {

  triggers = {
    critical_list = "${var.ses_critical_subscribe_list}"
  }

  provisioner "local-exec" {
    command = "python3 ../perf-dashboard/subscribe.py --deployment_group Astack --rochestack ${var.subdomain} --aws-region ${var.region} --aws-account ${var.es_cluster_id} --critical_subscribe_list ${var.ses_critical_subscribe_list}"

  }
}

