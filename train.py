from monai.networks.nets import UNet
from monai.networks.layers import Norm
from monai.losses import DiceLoss, DiceCELoss

import torch
from preprocess import prepare
from utilities import train

# 1. Define directories/devices globally (this is fine)
data_dir = 'C:/Users/rc670/Videos/Project X/Data_Train_Test'
model_dir = 'C:/Users/rc670/Videos/Project X/results/results' 
device = torch.device("cuda:0")

# 2. Define the model globally (this is fine)
model = UNet(
    spatial_dims=3,          # Changed from 'dimensions' to 'spatial_dims'
    in_channels=1,
    out_channels=2,
    channels=(16, 32, 64, 128, 256), 
    strides=(2, 2, 2, 2),
    num_res_units=2,
    norm=Norm.BATCH,
).to(device)

loss_function = DiceLoss(to_onehot_y=True, sigmoid=True, squared_pred=True)
optimizer = torch.optim.Adam(model.parameters(), 1e-5, weight_decay=1e-5, amsgrad=True)

if __name__ == '__main__':
    # 3. CRITICAL: Move 'prepare' INSIDE this block
    # This prevents worker processes from reloading the data repeatedly
    
    # Use cache=False to save RAM if you haven't switched to PersistentDataset yet
    data_in = prepare(data_dir, cache=False) 
    
    train(model, data_in, loss_function, optimizer, 100, model_dir)