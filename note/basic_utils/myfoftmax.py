import torch
def my_softmax_stable(x:torch.Tensor,dim=-1,keepdim=True):
    #尝试实现具有数值稳定性的softmax
    #即减去一个最大值
    x_max=x.max(dim=dim,keepdim=keepdim).values
    x_exp=torch.exp(x-x_max)
    return x_exp/x_exp.sum(dim=dim,keepdim=keepdim)

def my_softmax_sample(x:torch.Tensor,dim=-1,keepdim=True):
    #实现一个没有数值稳定的softmax
    x_exp=torch.exp(x)
    return x_exp/x_exp.sum(dim=dim,keepdim=keepdim)
if __name__ == '__main__':
    #测试my_softmax
    x_onedim=torch.Tensor([1,2,3])
    # print(f"测试一维张量{x_onedim}的稳定softmax输出为{my_softmax_stable(x_onedim)}")
    # print(f"测试一维张量{x_onedim}的非稳定softmax输出为{my_softmax_sample(x_onedim)}")
    x_twodim=torch.Tensor([[1,2,3],[4,6,8]])
    
    # #注意dim=-1的含义是对于每一个样本，都将最后一个维度看作操作的整体对象,如果只想求第一个维度中的某一行，需要先进行提取出来
    # print(f"torch.exp(x_twodim-x_max)的形状是{torch.exp(x_twodim-x_twodim.max(dim=-1,keepdim=True).values).shape}")
    # print(f"测试二维张量{x_twodim}的稳定softmax输出为{my_softmax_stable(x_twodim)}")
    # print(f"测试二维张量{x_twodim}的非稳定softmax输出为{my_softmax_sample(x_twodim)}")

    # print(f"测试二维张量的第一个维度的第一部分的softmax输出为{my_softmax_stable(x_twodim[0])}")

    # print(f"测试沿着第一个维度求softmax输出为{my_softmax_stable(x_twodim,dim=0)}")
    print(f"x_max的形状是{x_twodim.max(dim=-1,keepdim=True).values.shape}")
    print(f"测试x.max(dim=-1,keepdim=True)的输出为{x_twodim.max(dim=-1,keepdim=True).values}")
    print(f"测试x.max(dim=-1,keepdim=False)的输出为{x_twodim.max(dim=-1,keepdim=False).values}")
    # 注意到keepdim=True和False的输出形状是不同的，这是因为keepdim=True会保持原始张量的维度，而keepdim=False会将维度压缩掉,所以如果是false
    #后面的x-x_max就会报错
    # try:
    #     x_max=x_twodim.max(dim=-1,keepdim=False).values
    #     x_twodim-x_max
    # except Exception as e:
    #     print(f"使用Keepdim=False会报错，错误信息为:{e}")
    print(f"进行unsqueeze(-1)之前，x_max的形状为{x_twodim.max(dim=-1,keepdim=False).values.shape}")
    #如果想要不报错，要再把最后一个维度补充回去
    print(f"对x_max进行unsqueeze(-1)操作后，形状为{x_twodim.max(dim=-1,keepdim=False).values.unsqueeze(-1).shape}")