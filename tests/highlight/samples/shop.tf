# what is for sale
terraform {
  required_version = ">= 1.5"
}

variable "region" {
  type    = string
  default = "eu-west-1"
}

resource "aws_instance" "shop" {
  count         = 3
  ami           = data.aws_ami.linux.id
  instance_type = var.large ? "t3.large" : "t3.micro"
  tags = {
    Name = "shop-${count.index}"
    open = true
  }
  /* a script */
  user_data = <<-EOF
    echo ${var.region}
  EOF

  lifecycle {
    ignore_changes = [ami]
  }
}

output "names" {
  value = [for s in aws_instance.shop : upper(s.id) if s.id != null]
}
